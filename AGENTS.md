# Instructions for coding agents
Read docs/PROJECT_CONTEXT.md, docs/RESEARCH_DECISIONS.md, docs/EXPERIMENT_PROTOCOL.md, CONTRIBUTING.md and relevant task before modifying code.
- Treat Pending/Proposed as unapproved. Do not hardcode sample rate, pinout, signal mode, labels or calibration until confirmed.
- Implement one task at a time, with configuration, clear units, logging and tests. Report changed files, test commands and actual outcomes.
- Keep hardware access mocked in unit tests; distinguish synthetic data from participant recordings.
- Never upload participant identifiers, credentials, or raw participant data to this public repository.
- Split by trial/session/subject before fitting transforms or selecting models. Keep test set untouched.
- Do not energize or control participant-connected hardware without human approval and safety checks.
- Do not invent measurements, citations or conclusions. Preserve versioned outputs and source labels.
- Keep Ozdemir, DS1 and DS2 protocols separate. Use research/<dataset>/ for workstream artifacts; do not overwrite accepted artifacts.
- At handoff summarize task ID, changes, tests, blockers and proposed documentation updates.
