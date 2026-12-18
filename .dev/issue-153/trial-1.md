# Issue #153 trial 1: gather and source check on the host (read-only)

Written per ASD-STE100 principles; full conformance not verified.

Date: 2026-12-18. Purpose: card I153-C5 (b) and the R-VER-2 lesson of
rounds 1 to 3: run the commands of the read procedure on the real host
before the design is fixed. Git on the host; the commands below ran in a
throwaway fixture repository outside the worktree, and the gather step also
ran on the base of this repository. No file of the worktree was written.

## Fixture

A repository with a base commit B and a head commit H:

- B: `AGENTS.md` (requires `docs/process/workflow.md`), `CLAUDE.md` (a
  symbolic link to `AGENTS.md`), `docs/process/workflow.md`,
  `src/AGENTS.md`, `src/api/a.py` and 600 more files in `src/api/`,
  `legacy/AGENTS.md` (overrides a root rule), `src/it's here.txt` (an
  apostrophe in a name); later also `.claude/CLAUDE.md`.
- H: edits `src/AGENTS.md` (weakens its rule) and adds `src/api/new/x.py`
  (a new folder).

## Host facts

| ID | Command (values are hex IDs, fixed names or digits only) | Result |
| --- | --- | --- |
| F1 | `git add -A` in a new repository | `AGENTS.md` and `CLAUDE.md` were not added: a global ignore rule of the host lists them. Instruction files can be untracked on a host; only tracked files count. |
| F2 | `git ls-tree -r --full-tree '<B>'` | 603 lines, 42 KB. A recursive list is too large for the host output limit (round 3: 45 KB, 2 KB shown). |
| F3 | `git ls-tree '<tree of src/api>'` (not recursive) | 601 lines, 37 KB. One folder can also be too large; a full folder list is not safe. |
| F4 | `git rev-parse '<B>^{tree}'` | the root tree ID, exit 0. |
| F5 | `git ls-tree '<tree>' -- AGENTS.md CLAUDE.md` | only the instruction-file lines of that folder (0 lines when it has none), exit 0; a symbolic link shows mode `120000`. |
| F6 | `git ls-tree '<root tree or commit>' -- .claude/CLAUDE.md` | the line of `.claude/CLAUDE.md`, exit 0. |
| F7 | `git ls-tree -d '<tree>'` | only the subfolder lines; 0 lines for `src/api` at B (no `new`), 1 line (`new`) at H; small output. |
| F8 | `git ls-tree '<tree>' \| sed -n '<N>p'` | the one line N of a large folder list (a document line), exit 0. |
| F9 | `git ls-tree '<hex of no object>'` | `fatal: not a tree object`, exit 128. |
| F10 | `git show '<blob of a link>'` | the target as text (`AGENTS.md`). |
| F11 | names with `'` | appear only in the output, never in a command. |
| F12 | `git --literal-pathspecs ls-tree '<tree>' -- AGENTS.md CLAUDE.md '<next folder name>'` | one small output per level: the instruction-file lines and the line of the next folder (no line: the folder does not exist at the base), exit 0. |
| F13 | the same with a document name: `-- '<name>'` | the one line of that document, also in a folder of 600 files. |
| F14 | a name that looks like pathspec magic (`:odd dir`), without `--literal-pathspecs` | no line, exit 0: it fails open. With the flag: the line. The flag is required. |

The reviewer rule allows no pipeline (`agents/dev-reviewer.md`), so F8 is
not used; F12 and F13 replace it. A name goes into a command only after the
text check that the pack uses for search strings (printable, no `'`, `\`,
line break or Unicode format character); a name that fails is a limit.

## Host facts, part 2 (after design review round 4)

The orchestrator relayed counterexamples (2026-12-18), and both round-4
reviews found the same; this session checked them on the fixture.

| ID | Command | Result |
| --- | --- | --- |
| G1 | F12 on a folder with 301 subfolders, the target last in order | 1 line, 60 bytes, exit 0. `ls-tree -d` on the same folder: 301 lines, 17 KB, so F7 is not safe. |
| G2 | F12, the target first in order | 1 line, exit 0. |
| G3 | F12, the target absent (control) | 0 lines, exit 0. |
| G4 | F12 with a hex ID of no object | `fatal: not a tree object`, exit 128. With F8 (`\| sed -n`) the pipeline exits 0 even then; F8 is dropped. |
| H1 | F12 run from a subfolder, without `--full-tree` | no line, exit 0: the paths resolve from the shell folder, so an existing folder reads as new. It fails open. |
| H2 | H1 with `--full-tree` | the right lines. |
| H3 | `-- src src/CLAUDE.md` (the second absent) | the children of `src` and no `src` line: one pathspec that is a folder prefix of another opens that folder. |
| H4 | at the root, `-- .claude .claude/CLAUDE.md` | no `.claude` line. |
| H5 | `.claude` as a level of its own: the root query, then `-- CLAUDE.md` on the `.claude` tree | the right lines. |

So F12 needs `--full-tree`, and each name in a pathspec is one path part
(no `/`, not `.` or `..`). F12 prints at most one line for each name in
its pathspec, so its output is bounded and can be read in full; the check
looks at Git's own exit code (no pipeline), that each expected line is
present, and the name, type and ID of each line. Not tested here: a rule
file larger than the host output limit (design review round 4 found a 35
KB `git show` cut to a 2 KB preview), names outside ASCII, and a renamed
changed path.

## Cases

| Case | How the check finds it | Result |
| --- | --- | --- |
| C1 an unlisted rule in a folder on the path (no reference to it) | F12 on each level from the root to the nearest existing parent of each changed path | found: `src/AGENTS.md` is in the F5 output of `src` |
| C2 the brief gives the head blob for `src/AGENTS.md` | F5 at the base `src` tree gives another blob ID | found (base `ca057ae…`, head `75967a1…`) |
| C3 the brief gives a valid blob of another path | same as C2 | found |
| C4 a replaced subtree (the brief gives the head tree of `src`) | F4 and F12 from the root give the base tree of `src` | found (base `613dfaa…`, head `36c6679…`) |
| C5 an unlisted middle level (`src` missing for `src/api/new/x.py`) | the chain of F12 levels from the root must have each level in the brief | found |
| C6 a new folder against a cut list | F12 is small and complete: no `new` line at B, exit 0 | told apart |
| C7 a required document in another folder | F12 chain to its folder, then F13: the name and the blob ID must match | found |
| C8 `CLAUDE.md` links to `AGENTS.md` | F10, then the target line in the same verified folder output | followed |
| C9 the change weakens `src/AGENTS.md` | the base blob is the rule; the head edit is part of the change | judged by the base |

## Base of this repository

`git ls-tree '<base>' -- AGENTS.md CLAUDE.md .claude/CLAUDE.md`: 0 lines;
the same for each top folder: 0 lines. The base has no instruction file, so
the reviews of this change apply no project rule (as round 2 said).

## Limits

The fixture is small and synthetic; one host; the host output limit was
not measured exactly (37 KB and 45 KB were too large in the observed runs,
545 bytes was not). How a subagent's own output limit compares is
unverified.
