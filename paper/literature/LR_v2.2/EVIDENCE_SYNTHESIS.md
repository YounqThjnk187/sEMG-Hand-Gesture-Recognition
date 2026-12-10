# Evidence synthesis — scoped findings
## LR034 (direct competitor)
https://doi.org/10.3389/fresc.2026.1864998 — PDF §3.3–3.11, Tables 3/8/9, §5.3.
3 MyoWare, 13 participants, 3 sessions, 333.3 Hz/channel from 1 kHz aggregate, 600/400 ms window/hop, 12 TD features and RF. Pooled/repetition/session/LOPO accuracy 98.5/90.8/84.7/80.2%. Table 9 accepted-command accuracy 80.2→95.0%, issued-command FAR 19.8→5.0%, rejection 0→18.4%, median decision delay .60→1.95 s with combined gating/voting. Not full-coverage accuracy; conditional correct-issued fraction = .816×.95 = 77.52% if supports align. Rest gate rejection 80.9% (Table 8); complement 19.1% before voting, not final Rest FWR. Rest not a trained gesture class. Verify window manifest, calibration/split IDs and supports; don't infer misconduct from unclear counts. Web PDF screenshot failed, table text inspected.
## Other prior art
- LR033 https://doi.org/10.3389/fnbot.2017.00051: online Rest/motion errors, onset/offset locking; MMG comparator adds modality; two of ten participants excluded from aggregate. 
- LR047 https://arxiv.org/html/2409.14169v1: 43 participants, 42 directed transitions, 30 classifier/scheme combinations, rejection, onset/offset delay and instability. Author manuscript; final journal version check pending.
- LR007 https://doi.org/10.1007/s11517-026-03704-y: selective accuracy 51.1% full coverage to 68.3% at 50%; active-only 46.5% at 50%, Rest dominates improvement. Coverage must accompany accuracy.
- LR037 https://doi.org/10.3390/s21165677: LDA offline 97.9%, online 69.3%; tasks and denominators differ.
- LR032 https://doi.org/10.3389/fbioe.2024.1463377: 93% discrete recognition on 306 unseen users, not continuous sliding windows.
- LR023 local PDF p13 Fig17 138/156=88.46%; p14 conclusion 89.10%. LR027 local PDF p13 Fig13 7563/7744=97.66% All Confusion Matrix, not held-out only. Both exact source archive figures rechecked.
## Candidate positioning (not verified novelty)
Low-cost, 3CH, confidence rejection, voting, grouped validation, Rest/motion and transition metrics all have prior art. Investigate a matched causal protocol with explicit Rest/Active/Unknown/OOD, context-specific event duration, per-subject coverage, active recall, session variability and latency constraints. Need independent data and formal citation tracing; no novelty assertion.
