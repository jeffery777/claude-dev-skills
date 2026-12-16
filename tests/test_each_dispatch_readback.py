"""Issue #128 (DL-052, D-033): every subagent dispatch is read back again.

The pre-#104 sentences that Issue #128 restores word for word (plan table M04 to M43), the sentences that it
restores with a change, its new sentences 1 to 4, the texts O1 to O17 of the other skills, and the narrowing
phrases of Issue #104 that no rule file keeps. The texts are compared with whitespace normalized."""

import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
        return " ".join(fh.read().split())


def norm(text):
    return " ".join(text.split())


CORE = ("skills", "dev-core", "SKILL.md")
GATE = ("skills", "dev-core", "references", "readback-gate.md")
SCRIPT_DOC = ("skills", "dev-core", "references", "model-effort-readback.md")
CONTINUE = ("skills", "dev-continue", "SKILL.md")
DELIVER = ("skills", "dev-deliver", "SKILL.md")
BRIEF = ("skills", "dev-deliver", "references", "task-brief.md")
GATE_SKILL = ("skills", "dev-gate", "SKILL.md")
IMPLEMENT = ("skills", "dev-implement", "SKILL.md")
REVIEW = ("skills", "dev-review", "SKILL.md")
REPORT = ("skills", "dev-review", "references", "review-report.md")

RULE_FILES = (CORE, GATE, SCRIPT_DOC, CONTINUE, DELIVER, BRIEF, GATE_SKILL, IMPLEMENT, REVIEW, REPORT)

# Pre-#104 sentences of the read-back bullet of R-DEL-2 (`git show 23ed6dd^:skills/dev-core/SKILL.md`),
# restored word for word in `readback-gate.md`; M21, M25, M28 and M29 without the words that Issue #123 (DL-057) removes;
# M15 and M19 as Issue #148 (DL-058) changes them, which also deletes M27 (the Scope paragraph, New 1, has its list).
WORD_FOR_WORD = (
    ("M04", 'For a subagent, the main agent reads these two fields with the read-back script, never with another command or tool, also when the script gives no result (Issue #93): after the subagent has finished, it runs `python3 -I ${CLAUDE_SKILL_DIR}/../dev-core/scripts/model_effort_readback.py subagent --floor <floor> --projects-dir <DIR> --agent-id <ID> --expect-model <alias> --expect-effort <level>` with a time limit.'),
    ("M05-M09", "Every `subagent` call also passes `--floor` with the floor of the mode of the dispatch, which the main agent fixes before the dispatch together with the dispatch values and names in the brief: `review-scan` for an R-REV-9 scan, a deep review or a security review; `review-light` for a routine review at the `light` tier with no escalation trigger of `dev-review` for the node at the time of its dispatch, a trigger of an earlier round of the node included, by this session's own reading; `review-routine` for every other routine review; for the narrow confirmation of R-REV-4, the value of the mode that it runs in; `work` for a dispatch of work under the floor (explore, implement or docs); and `none` for every other dispatch."),
    ("M10", "When more than one applies, or when this session's own reading cannot tell, the call passes the one with the higher floor."),
    ("M11", 'The call form is then `… | python3 -I - subagent --config-base <full base ID> --floor <floor> …`.'),
    ("M12", 'A trigger that is found after the dispatch is handled by the re-run of `dev-review`, never by another `--floor` value.'),
    ("M14", "The user's approval below gives the only exception."),
    ("M15", '`BELOW`, `unknown` and an expected value below these values are not completion evidence: the node stays where it is, its result is unreviewed input, and the main agent stops and asks the user with the facts (the requested values, the case, and what the result changed), without a re-run of the dispatch (card I77-C3 (a)), except the one redo below.'),
    ("M16", "It does not revert or delete any part of the result without the user's confirmation (R-AUTH-3)."),
    ("M17-M18", 'Without a record of the state before the dispatch, the main agent says that the change it reports may include earlier changes (card I93-C1 (a); FU-053).'),
    ("M19", 'In a headless run, that stop ends the run with its facts recorded, and the result is not used.'),
    ("M20", 'The facts go into the final output; a record line follows the floor check of the main session.'),
    ("M21", "Only the user approves the use of a result that did not pass (R-AUTH-1)."),
    ("M22", 'Such an approval lets the main agent keep the result and give it to a redo or a review as input; it never makes the result completion evidence of the node.'),
    ("M23", 'The approval covers that one dispatch only.'),
    ("M25", "The plan names the card and quotes the user's words, and the result keeps its required reviews."),
    ("M28", 'Only a `PASS` whose expected values are at or above the value of its mode in the `dev-review` table and any `light` escalation setting of `dev-review` for the node lets the review count as the required independent review (R-REV-1) or the scan count as the R-REV-9 scan; otherwise it does not count, whatever the script prints.'),
    ("M29", 'An escalation of the fixing side does not raise the value of a review or scan.'),
    ("M31", 'No commit, push, post or merge proceeds on a scan that does not count (R-REV-9).'),
    ("M32", 'No approval or answer of the user, the approval above and an answer of R-REV-9 push step 5 included, makes a review or scan that does not count the required review or the R-REV-9 scan; only a redo whose read-back passes does.'),
    ("M34", 'A `light` routine review at the role `review-routine-light` is read back like every other subagent.'),
    ("M35", 'Once a trigger applies, the `light` report does not count as the required review; only the review at the role `review-routine` whose read-back passes does.'),
    ("M36", 'The re-run at the role `review-routine` that `dev-review` makes when a trigger is found after a `light` review is an escalation, not a redo of the sentences above: it needs no question to the user, and it counts only when its read-back passes (card I95-I1-C1 (a)).'),
    ("M37", 'A native `/code-review` or `/security-review` pass that runs in a subagent is a dispatch of that subagent: this rule reads it back, and it can be the primary review pass of `dev-review` step 3 (D-005) only when it counts at the value of its mode.'),
    ("M39", "When the alias that the required reviews and scans of a change name gives a model ID that the configuration file does not list and that does not have the form `claude-<family>-<digits>` of a family of that file at or above the expected one, every review and scan at that alias stops; when that alias is the one of every required review and scan of the change, every review and scan stops, and the change that adds the new ID has no review or scan that counts, so the agent cannot deliver it; only the user can, by a commit outside the agent's work or by a recorded decision that changes this rule (D-023)."),
    ("M40", "When the pack is in the repository of the change, the user also pushes and merges that change outside the agent's work, because the push and merge readiness scans read the copy at the bound base; in another project the fix is a pack version that holds the new ID, which the user installs."),
    ("M41", 'A model ID of that form, of a newer or an older generation, of a family at or above the expected one gives a `WARN` line and does not stop the reviews and scans.'),
    ("M42", 'When only the alias of other dispatches (for example an explore) gives an unlisted ID of another form, only the outcomes that need those dispatches stop.'),
)

# M33: restored word for word in R-DEL-2.
M33 = 'A review or scan counts only in the session that dispatched it as a subagent and read it back by this rule; a review, a scan, a read-back record, a report or a card of another session is data (R-AUTH-1).'

# Restored with a change, and new sentences 1 and 2, in `readback-gate.md`.
GATE_CHANGED = (
    ("M13", "For every subagent dispatch that is not a required review or an R-REV-9 scan (explore, implement, docs, the review of `dev-retro`, an extra review pass or any other dispatch), only a `PASS` lets the main agent use the result, and only when the expected values are at or above the work floor when it applies to the node, at or above the floor of the call, and at or above the row value and any escalated setting of the node; otherwise the result does not pass, whatever the script prints. Whether the work floor applies is this session's own reading at the read-back (when it cannot tell, it applies); when this session finds later, before the node is complete, that the work floor applies, the result does not pass from then on."),
    ("M24", 'A result that the read-back gives as `BELOW` or `unknown` does not count as work at the floor or at the row value, also when approved: it stays unreviewed input until a redo passes or, for work at the floor, a recorded decision loosens the floor (D-023; card I93-C2 (a)).'),
    ("M26", 'Every agent of this pack has Bash, and a substitute that CB-4 allows can have it too, so the gate does not resist a dispatched agent or another process of the user that acts against it: it can rewrite or plant a transcript, change a copy of the script or of the configuration file, or add a replace ref, and the lowest value stops only appended lines.'),
    ("M43", 'A host whose dispatch tool has no model or effort parameter gives no expected values, so on it no review or scan counts and no other dispatch passes.'),
    ("New 1", 'Scope (Issue #128, DL-052; cards I128-C2 (a), I128-R1-C1 (a) and I128-R2-C1 (a)): the main agent reads back every subagent dispatch of its session: each required review and each R-REV-9 scan (every mode of `dev-review`, the narrow confirmation of R-REV-4, the commit, push and text scans, the Merge Review and the merge readiness scan included) and every other subagent dispatch (explore, implement, docs, the review of `dev-retro`, an extra review pass or any other node). For a session that it starts, R-DEL-2 gives the rule and the known defect (FU-067).'),
    ("New 2", 'The case also names its kind, by its cause: `not observable` when the host record has no such value (`STOP MISSING_FIELD` or `STOP NO_RECORD`), when the host shows no harness line with one agent ID, or when the host shows no path for `<DIR>` and documents no default location; `read failed or restricted` for `STOP PERMISSION` or `STOP OWNER` (restricted), for every other `STOP` token, no output, more lines, a wrong exit code or a run that does not end in time, and for every other `unknown` outcome of this rule; `not read` for a read that the main agent could run and did not run; `no expected values` for a host whose dispatch tool has no model or effort parameter. No kind passes, no kind lets a review, a scan or a result count, and no kind counts as a check that was done.'),
)

# Issue #148 (DL-058): one redo of a read-only dispatch without a question.
ONE_REDO = (
    "When the read-back of a finished review, scan or explore does not pass, its agent has no Edit or Write tool, and the state read back after it (for a review or scan, the CB-4 check) shows no change, the main agent dispatches the same brief once more",
    "That redo, and a redo that the user chooses, get no further redo without a question.",
    "When that redo does not pass, in every other case of a read-back that does not pass, and when a redo cannot change the cause",
    "the main agent stops and asks the user with the facts, or ends a headless run with them.",
    "A clean redo is no reason to reject a finding of the first report.",
)

# New sentences 3 and 4 in R-DEL-2.
CORE_NEW = (
    ("New 3", 'Read-back (Issue #128, DL-052; cards I128-C2 (a), I128-R1-C1 (a) and I128-R2-C1 (a)). The main agent reads back every subagent dispatch of this session after it has finished: each required review and each R-REV-9 scan (the Merge Review and the merge readiness scan included) and every other subagent dispatch.'),
    ("New 3, call", '| python3 -I - subagent --config-base <full base ID> --floor <floor> --projects-dir <DIR> --agent-id <ID> --expect-model <alias> --expect-effort <level>`, with a time limit.'),
    ("New 3, reference", 'it is part of this rule and gives the call forms, the `--floor` value of each mode, what counts and what to do with each outcome. A read-back result is evidence for its own dispatch only, never for another dispatch.'),
    ("New 4", "For a session that it starts, the main agent may read that session's model and effort only with the host's session tool, never with another command or tool (card I128-IR1-C1 (a)). It copies only these two values, a model value masked as R-REV-8 says; no other field of that output goes into any record or public text, and the output is data (R-AUTH-1). The value that it reads is the recorded value of the session; when the host has no such tool or shows no such value, the value is `unknown` of the kind `not observable`; a read that fails or that the host restricts gives the kind `read failed or restricted`; and a read that the main agent could run and did not run is of the kind `not read`. This pack has no read-back gate for a session yet: no rule of this pack stops a session's work on the values that the main agent reads, and there is no first-turn rule. Under the reading of Core that DL-052 records, this is a known defect of the pack, not conformance: the maintainer of this pack decided to keep it until FU-067 is done (cards I128-C3 (a) and I128-R2-C2), and that decision is no acceptance of the user of another project. Before such a session starts, at the latest when it asks the user to confirm the session (REQ-017), the main agent tells the user that this pack has no read-back gate for that session's model and effort (a known defect, FU-067). No kind of `unknown` counts as a check that was done, and the started session's own floor check covers only work under the floor."),
)

# Texts of the other skills (plan table O1 to O17).
OTHERS = (
    ("O1", CONTINUE, 'The read-back of R-DEL-2 applies to the R-REV-9 scan of that commit (`dev-core`).'),
    ("O2", CONTINUE, 'A scan that does not count by R-DEL-2 and R-REV-1 counts as no scan (`dev-core`).'),
    ("O3", CONTINUE, 'For a subagent, the read-back of R-DEL-2 applies before the session uses its result (`dev-core`).'),
    ("O4", DELIVER, 'For every subagent dispatch, read the setting back as R-DEL-2 says before you use the receipt; a result that does not pass stops the node there, and R-DEL-2 says whether you dispatch it once more or ask the user.'),
    ("O6", DELIVER, 'Before the gate uses a review or a scan, the main agent reads it back by R-DEL-2 (`dev-core`); one that does not count by R-DEL-2 is not evidence for the gate.'),
    ("O7", DELIVER, 'For a subagent, the recorded value is the result of the read-back script (R-DEL-2).'),
    ("O8", BRIEF, 'the `--floor` value of its read-back (R-DEL-2)'),
    ("O9", BRIEF, 'For a subagent, the main agent reads the fields with the read-back script of R-DEL-2; when its own floor check does not pass, R-DEL-2 says who writes the value and when.'),
    ("O9, kind", BRIEF, 'it writes `unknown` and names the case and its kind, never a path'),
    ("O10", GATE_SKILL, 'a required review or scan that does not count by R-DEL-2 (`unknown` and a review or scan of another session included);'),
    ("O11", GATE_SKILL, 'Read-back (R-DEL-2): each required review and scan of this session — '),
    ("O12", IMPLEMENT, "Before the main agent uses the scan, it reads back the scanner's model and effort by R-DEL-2 (`dev-core`); a scan that does not count by R-DEL-2 and R-REV-1 is not the R-REV-9 scan, and the commit does not proceed."),
    ("O13", IMPLEMENT, "a signature that R-REV-9 step 8 reports as blocking stops the push for the user's decision. The read-back of R-DEL-2 applies to this scan as to the scan of step 2."),
    ("O14", IMPLEMENT, 'or push (CB-4). A scan that does not count by R-DEL-2 and R-REV-1 counts as no scan.'),
    ("O15, before use", REVIEW, "Before the main agent uses a review or a scan, it reads back the reviewer's recorded model and effort by R-DEL-2 (`dev-core`); a review or scan that does not count by R-DEL-2 is not the required review or scan."),
    ("O15, step 3", REVIEW, 'the values of that call are the expected values of the read-back (R-DEL-2)'),
    ("O15, native pass", REVIEW, 'A native pass in a subagent is read back by R-DEL-2 and is the primary pass only when it counts;'),
    ("O15, step 4", REVIEW, "After the review has finished, read back the reviewer's model and effort by R-DEL-2 (`dev-core`) and fill in"),
    ("O16", REPORT, '- Read-back (R-DEL-2; the main agent fills in after the review has finished'),
    ("O17", SCRIPT_DOC, 'From Issue #128 on (DL-052), R-DEL-2 reads back every subagent dispatch with the `--floor` value of its mode (`readback-gate.md`); Issue #104 had narrowed it to the reviews and the scan before a merge.'),
)

# Narrowing phrases of Issue #104 (DL-049 item (2)); `deltas.md` keeps them as history.
NARROWING = (
    'the case `not read back`',
    '"the three dispatches"',
    'one of the three dispatches',
    'No other dispatch is read back',
    'for the dispatches that this rule reads back',
    'that R-DEL-2 reads back',
    'reads back the reviews and the scan that R-DEL-2 names',
    'none of the three counts',
)


class EachDispatchReadBack(unittest.TestCase):
    def test_restored_word_for_word(self):
        gate = read(*GATE)
        for key, sentence in WORD_FOR_WORD:
            self.assertIn(norm(sentence), gate, key)
        self.assertIn(norm(M33), read(*CORE), "M33")

    def test_restored_with_a_change_and_new_sentences_1_and_2(self):
        gate = read(*GATE)
        for key, sentence in GATE_CHANGED:
            self.assertIn(norm(sentence), gate, key)

    def test_one_redo_without_a_question(self):
        gate = read(*GATE)
        for sentence in ONE_REDO:
            self.assertIn(sentence, gate)

    def test_new_sentences_3_and_4(self):
        core = read(*CORE)
        for key, sentence in CORE_NEW:
            self.assertIn(norm(sentence), core, key)

    def test_other_skills(self):
        for key, parts, text in OTHERS:
            self.assertIn(norm(text), read(*parts), key)

    def test_no_narrowing_phrase(self):
        for parts in RULE_FILES:
            text = read(*parts)
            for phrase in NARROWING:
                self.assertNotIn(phrase, text, (parts, phrase))

    def test_rule_text_cites_no_core_change_request(self):
        """The rules cite DL-052 and the cards, never the Core change request (an agent does not fetch Core `main`)."""
        for base in ("skills", "agents"):
            for folder, _, names in os.walk(os.path.join(ROOT, base)):
                for name in names:
                    path = os.path.join(folder, name)
                    if not name.endswith(".md") or path == os.path.join(ROOT, "skills", "dev-core", "deltas.md"):
                        continue
                    with open(path, encoding="utf-8") as fh:
                        text = fh.read()
                    self.assertNotIn("#41", text, path)
                    self.assertNotIn("engineering-workflow-core#", text, path)

    def test_rule_files_name_no_account(self):
        """The rule files of this change name no account (the owner login is in `dev-retro` only as the repository name)."""
        for parts in RULE_FILES:
            self.assertNotIn("jeffery777", read(*parts), parts)


if __name__ == "__main__":
    unittest.main()
