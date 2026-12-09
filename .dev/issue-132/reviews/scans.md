# Issue #132 R-REV-9 text, push and merge scans

Rebuilt 2026-12-09 from this session's transcript. Every scan below was a
`dev-security-reviewer` dispatch at `opus`/`xhigh` in the background, read
back after its task notification with the base blob of the script,
`--floor review-scan`; each read-back gave `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0.

| Scan | Target | Verdict | Findings and disposition |
| --- | --- | --- | --- |
| Issue text | Issue #132 title and body before the post | PASS | SEC-I-01 (NIT, the "no tools" wording for the dispatch runs) and SEC-I-02 (NIT, desktop facts not attributed): fixed in the REQ-009 text and the PR body; the Issue body was posted as scanned and not edited |
| Commit scans | rounds 1 to 3 | PASS | see `impl-rounds.md` |
| Post-push | the pushed commit `433b09d` (step-8 view of `push-scan.md`) | PASS | PPS132-01 (NIT, recorded): the push ran before the push-scan procedure; the dry-run and the forced-update check of that time cannot be redone |
| PR text (1) | PR #133 title and body | PASS | none |
| PR text (2) | the body after one sentence changed | PASS | none |

Deterministic checks of the main agent before the post-push scan: remote
names, the single equal fetch and push URL of `origin` (PASS), the
`ls-remote` ID list, the signature check of the pushed range (no output)
and the Git LFS pointer count (0). The R-REV-9 awk precheck of each text
printed no line.

## Scans of 2026-12-09 (merge-side fixes MR133-01, MR133-02)

| Scan | Target | Verdict | Findings and disposition |
| --- | --- | --- | --- |
| Merge commit | the staged merge of `origin/main` (`75429b2`) into `433b09d`, index tree `988058bb4e594674a39fa8b8ccece3428ace01a7`, identity, message | PASS | MCS133-01 (NIT, recorded): the parent `75429b2` is a platform squash merge with a GitHub `gpgsig`; no new signature. The merge adds no content of its own (patch-id and line comparison both ways). Commit `35ae959786b895b01da578a50bfe59d1f36e1483` has that tree, parents `433b09d` and `75429b2`, no `gpgsig`, and the scanned message |
| Record commit, first try, with a Security Diff Scan | staged tree `e0af1064f9f6722cb6039fa3b16aead2d0b676fc` on `35ae959` | PASS | RCS133-01 (NIT): the header of `retest-results.md` said only model and effort fields were read, but the file also gives exit codes and reply words; fixed (the header names their source) |
| Record commit, second try | staged tree `2601b2ee1766a108a001e6a9f2defbf3c94b9460` | PASS | RCS133-02 (NIT): the plan gave a UTC time to the second from the main session's transcript; removed with the RR2-133-01 fix |

The scans of the record commit, the push and the PR text go in the PR
body and the gate card; this file is part of the record commit, so it
cannot hold the scan of the final staged tree of that commit.
