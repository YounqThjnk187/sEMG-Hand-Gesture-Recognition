# Instructions for coding agents
Read docs/PROJECT_CONTEXT.md, RESEARCH_DECISIONS.md, EXPERIMENT_PROTOCOL.md and relevant task before modifying code.
- Treat Pending/Proposed as unapproved. Do not hardcode sample rate, pinout, signal mode, labels or calibration until confirmed.
- Implement one task at a time, with configuration, clear units, logging and tests. Report changed files, test commands and actual outcomes.
- Keep hardware access mocked in unit tests; clearly distinguish synthetic test data from participant recordings.
- Do not access participant identifiers, credentials, or raw participant data unless explicitly authorized and compliant with the approved protocol. Never upload them by default.
- Split by trial/session/subject before fitting transforms or selecting models. Keep test set untouched.
- Do not energize or control participant-connected hardware without human approval and safety checks.
- Do not invent measurements, citations or experimental conclusions. Note unverified claims.
- Preserve raw files; use versioned outputs. Do not overwrite accepted artifacts without approval.
- At handoff: summarize task ID, changes, tests, open blockers and suggested doc updates.
