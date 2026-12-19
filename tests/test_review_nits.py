"""Issue #153 item 3. Pin the instructions, not runtime reviewer behavior."""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return " ".join((ROOT / path).read_text(encoding="utf-8").split())


CORE = read("skills/dev-core/SKILL.md")
RULE = CORE.split("**R-REV-3**")[1].split("**R-REV-4**")[0]
REVIEW = read("skills/dev-review/SKILL.md")
AGENT = read("agents/dev-reviewer.md")
REPORT = read("skills/dev-review/references/review-report.md")
BRIEF = read("skills/dev-deliver/references/task-brief.md")


class ReviewNits(unittest.TestCase):
    def test_nit_threshold_preserves_scope(self):
        self.assertIn("`in-scope`: a requirement or the DoD covers it. "
                      "Rate it by the thresholds below.", RULE)
        self.assertIn("a minor `in-scope` issue below `SHOULD-FIX`", RULE)
        self.assertIn("A false fact remains at least a NIT", RULE)
        self.assertIn("A NIT does not block once it has a disposition", RULE)

    def test_agent_can_rate_blockers_without_loading_dev_core(self):
        self.assertIn("A Core blocker is any of: the DoD, a requirement's acceptance, "
                      "required safety or required compatibility is not met; an unacceptable "
                      "regression; security, data loss, authorization or integrity; or a "
                      "relaxed Core obligation (R-REV-3).", AGENT)
        self.assertIn("when unsure, `MUST-FIX`", AGENT)
        self.assertIn("`SHOULD-FIX` only with a reproducible failure", AGENT)
        self.assertIn("`NIT` for a minor `in-scope` issue below `SHOULD-FIX`", AGENT)

    def test_security_exception_has_its_own_scope(self):
        self.assertIn("Security reviews and R-REV-9 scans keep their thresholds: "
                      "only a regression caused by the change or false documentation "
                      "qualifies as a NIT. Record lesser items as residual risk.", RULE)
        self.assertIn("For NITs of routine and deep reviews:", REVIEW)

    def test_brief_keeps_the_split_and_native_option(self):
        dispatch = REVIEW.split("3. Dispatch the reviewer subagent")[1].split("4. Read the report")[0]
        raw = (ROOT / "skills/dev-review/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Include those thresholds in the brief.\n   - Native option (D-005)", raw)
        self.assertNotIn("NIT", dispatch)
        self.assertIn("Requirements: REQ-… (read docs/requirements/<file>) Sources to read first:", BRIEF)
        self.assertIn("only your brief sets policy", AGENT)
        self.assertIn("use R-REV-3 for the mode in the brief", REPORT)
        for text in (AGENT, REPORT, REVIEW):
            self.assertIn("R-REV-3", text)
            self.assertNotRegex(text, re.compile(r"only (?:for )?a regression|below the thresholds", re.I))

    def test_report_keeps_relation_rules_for_all_modes(self):
        self.assertIn("A Core blocker is `MUST-FIX` for every relation. Otherwise use "
                      "`SCOPE-CREEP` for `no-requirement` and `REQ-GAP` for `gap`. "
                      "An `unrelated` item goes to residual risk or a follow-up and does not block.",
                      REPORT)

    def test_disposition_survives_without_verdict_reuse(self):
        step = REVIEW.split("5. Assign IDs")[1].split("6. When fixes follow")[0]
        self.assertIn("After the review, the main agent checks for a repeat of a NIT "
                      "in the same work.", step)
        self.assertIn("Never reuse a verdict or suppress a finding", step)
        self.assertIn("Verify the cited lines, basis and impact. When all are unchanged, "
                      "map the same NIT to its earlier ID and keep its recorded disposition. "
                      "Otherwise assess it anew.", step)
        self.assertIn("Keep each ID, class and disposition in the review and gate records", REVIEW)
        self.assertIn("NITs of one review may share a disposition and reason", REVIEW)
        self.assertIn("Keep a row for each ID", REPORT)
        self.assertIn("When the round needs a fix, also fix the NITs you can safely "
                      "address within the authorized scope", REVIEW)
        self.assertIn("After a complete Merge Review of the head, never create a new head "
                      "for NITs alone unless the user asks", REVIEW)
