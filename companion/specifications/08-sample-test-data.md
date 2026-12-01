# Appendix H — Sample test data

> Transcribed from the book appendix. See the full book for explanatory context.

TD-v1.0 | Synthetic examples

All names and IPs here are fictional. Use reserved documentation ranges 192.0.2.0/24 or 198.51.100.0/24.

A1 12:00Z ada login failure 192.0.2.10 user

A2 12:01Z ada login failure 192.0.2.10 user

A3 12:02Z ada login failure 192.0.2.10 user

A4 12:03Z ada login failure 192.0.2.10 user

A5 12:10Z ada login failure 192.0.2.10 user

Expected: one burst for ada, evidence A1..A5.

B1..B3: three failed admin-login records for root-demo; B4: later success in window. Expected: admin review.

Create these records as JSONL; never include real customer logs in public examples.

Reader lab

Review the material above. Circle anything ambiguous. Identify at least one requirement ID and one way to prove it. Write your revision below.

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________
