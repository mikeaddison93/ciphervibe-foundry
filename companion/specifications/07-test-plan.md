# Appendix G — Test plan

> Transcribed from the book appendix. See the full book for explanatory context.

TP-v1.0 | What to run

T-001 Positive: five failures in 600 seconds, one burst.

T-002 Boundary: four failures, no burst; exactly 600 seconds, burst; 601 seconds, no burst.

T-003 Parser: valid/broken/valid lines gives two accepted and one rejected with line 2.

T-004 Admin review: three prior failed admin-logins followed by success; one review alert.

T-005 Determinism: same ordered fixture produces same alerts and counts.

T-006 Safety: inspect imports and subprocess usage; verify offline design.

Record environment, commands, expected, actual, pass/fail, defect reference, and reviewer.

Reader lab

Review the material above. Circle anything ambiguous. Identify at least one requirement ID and one way to prove it. Write your revision below.

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________
