"""Synthetic restricted transport. No gate imports or consumes this module."""

import asyncio
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import uuid


class Incomplete(Exception):
    pass


def require(ok, reason):
    if not ok:
        raise Incomplete(reason)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate field")
        result[key] = value
    return result


TOOLS = ("Read", "Grep", "Glob")


class Stream:
    """Only the native tool result and the visible numbered text together count."""

    def __init__(self, root, session, mandatory):
        self.root = root
        self.session = session
        self.remaining = dict(mandatory)
        self.limitations = []
        self.calls = {}
        self.used = set()
        self.model = None
        self.text_blocks = []
        self.last = None
        self.result = None

    def accept(self, row):
        require(
            self.result is None
            and row["session_id"] == self.session
            and row.get("parent_tool_use_id") is None,
            "session or trailing data",
        )
        kind, sub = row["type"], row.get("subtype")
        if self.model is None:
            require(
                (kind, sub) == ("system", "init")
                and row["cwd"] == str(self.root)
                and row["permissionMode"] == "dontAsk"
                and sorted(row["tools"]) == sorted(TOOLS)
                and row["served_by_anthropic"] is True
                and all(
                    row[k] == []
                    for k in ("mcp_servers", "skills", "slash_commands", "additional_directories")
                )
                and not any(row.get(k) for k in ("plugin_errors", "mcp_server_errors", "memory_paths"))
                and all(
                    p["source"].endswith("@builtin") and p["path"] == "builtin" for p in row["plugins"]
                ),
                "init",
            )
            version = row["claude_code_version"]
            require(
                re.fullmatch(r"\d+\.\d+\.\d+", version)
                and tuple(map(int, version.split("."))) >= (2, 1, 339),
                "version",
            )
            self.version = version
            self.model = row["model"]
            require(re.fullmatch(r"claude-opus-[0-9]+(?:-[0-9]+)*", self.model), "model")
        elif row.get("permissionMode", "dontAsk") != "dontAsk":
            raise Incomplete("unexpected event: permission drift")
        elif kind == "assistant":
            msg = row["message"]
            require(not row.get("error"), "assistant error")
            require(msg["model"] == self.model, "model drift")
            self.last = None
            for block in msg["content"]:
                if block["type"] == "tool_use":
                    self.call(block)
                elif block["type"] == "text":
                    self.last = block["text"]
                    if self.last.strip():
                        self.text_blocks.append(self.last)
                else:
                    require(block["type"] == "thinking", "assistant action")
        elif kind == "user":
            (block,) = row["message"]["content"]
            require(block["type"] == "tool_result", "tool result")
            name, path = self.calls.pop(block["tool_use_id"])
            if block.get("is_error"):
                self.limitations.append(name + " lookup failed")
                return
            data = row["tool_use_result"]
            actual = self.inside(str(path), strict=True)
            if name == "Read":
                require(self.inside(data["file"]["filePath"], strict=True) == actual, "returned path")
            else:
                if name == "Glob" and data.get("truncated"):
                    self.limitations.append(name + " result truncated")
                require(isinstance(data["filenames"], list), "search paths")
                for filename in data["filenames"]:
                    self.inside(filename, strict=True)
            if name == "Read" and path in self.remaining:
                expected = self.remaining[path]
                data = row["tool_use_result"]["file"]
                numbered = "\n".join(f"{i}\t{line}" for i, line in enumerate(expected.split("\n"), 1))
                if data.get("content") == expected and block.get("content") == numbered:
                    del self.remaining[path]
                else:
                    self.limitations.append("Read result differs")
        elif kind == "result":
            require(
                not row.get("permission_denials") and not row.get("safety_stops"),
                "permission or safety stop",
            )
            require(sub == "success" and row.get("is_error") is False, "host failure")
            require(row.get("stop_reason") == "end_turn", "stop reason")
            require(not self.remaining, "unread parts")
            require(
                not self.calls
                and self.last
                and self.last.strip()
                and row["result"] == self.last
                and not any(
                    line.strip() == "GATE-RESULT" or line.strip().startswith("GATE-RESULT:")
                    for text in self.text_blocks
                    for line in text.splitlines()
                ),
                "incomplete result",
            )
            # Only visible reviewer output from this dispatch, never thinking or tool results.
            if len(self.text_blocks) > 1:
                self.limitations.append("Earlier reviewer text retained")
            self.result = "\n".join(self.text_blocks)
        else:
            require(
                kind == "rate_limit_event"
                or (
                    kind == "system"
                    and (
                        sub in ("thinking_tokens", "api_retry")
                        or (sub == "status" and row.get("status") is None)
                    )
                ),
                "unexpected event",
            )

    def inside(self, value, strict=False):
        require(value and value == value.strip() and not value.startswith("~"), "ambiguous path")
        path = (self.root / value).resolve(strict=strict)
        require(path.is_relative_to(self.root), "outside packet")
        return path

    def call(self, block):
        name, args, key = block["name"], block["input"], block["id"]
        require(name in TOOLS and key and key not in self.used, "tool identity")
        self.used.add(key)
        value = args.get("file_path" if name == "Read" else "path") or "."
        path = self.inside(value)
        if name == "Glob":
            pattern = args.get("pattern") or ""
            if pattern.startswith("/"):
                require(pattern.startswith(str(self.root) + "/"), "pattern")
            require(not pattern.lstrip().startswith("~") and ".." not in pattern.split("/"), "pattern")
        self.calls[key] = name, path


async def launch(executable, root, prompt, adapter, required, role):
    session = str(uuid.uuid4())
    stream = Stream(root, session, required)
    args = [
        str(executable),
        "-p",
        "--restricted",
        "--permission-mode",
        "dontAsk",
        "--tools",
        ",".join(TOOLS),
        "--disallowedTools",
        "mcp__*",
        "--strict-mcp-config",
        "--disable-slash-commands",
        "--include-hook-events",
        "--session-id",
        session,
        "--model",
        role["family"],
        "--effort",
        role["effort"][0],
        "--verbose",
        "--output-format",
        "stream-json",
        "--system-prompt",
        adapter,
    ]
    env = {k: os.environ[k] for k in ("HOME", "USER", "TMPDIR") if k in os.environ}
    env["PATH"] = "/usr/bin:/bin"
    proc = await asyncio.create_subprocess_exec(
        *args,
        cwd=root,
        env=env,
        start_new_session=True,
        limit=2**20,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    try:
        proc.stdin.write(prompt.encode())
        await proc.stdin.drain()
        proc.stdin.close()
        async for line in proc.stdout:
            require(line.endswith(b"\n"), "partial event")
            stream.accept(json.loads(line.decode(), object_pairs_hook=unique))
        require(await proc.wait() == 0 and stream.result, "missing completion")
    finally:
        if proc.returncode is None:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except (ProcessLookupError, PermissionError):
                # On Darwin the group can already be exiting before asyncio
                # delivers the child status. Still reap and drain this child.
                try:
                    proc.kill()
                except ProcessLookupError:
                    pass
            await asyncio.wait_for(proc.communicate(), 10)
    return stream


def readback(reader, stream, role):
    args = [
        sys.executable,
        "-I",
        "-B",
        str(reader),
        "restricted",
        "--projects-dir",
        str(Path.home() / ".claude/projects"),
        "--agent-id",
        stream.session,
        "--init-model",
        stream.model,
        "--expect-model",
        role["family"],
        "--expect-effort",
        role["effort"][0],
        "--floor",
        "review-scan",
    ]
    result = subprocess.run(args, capture_output=True, timeout=60)
    require(
        not result.stderr
        and result.returncode in (0, 4)
        and result.stdout.startswith(
            b"NOT-COUNTABLE PASS " if result.returncode == 0 else b"NOT-COUNTABLE WARN "
        ),
        f"readback failed (exit {result.returncode})",
    )
    return result.stdout.decode().strip()
