# Appendix C — Functional Design Specification

> Transcribed from the book appendix. See the full book for explanatory context.

FDS-v1.0 | Flows and conditions

Trigger: a local command supplies an input path and optional output path.

Precondition: the file exists and is readable; command arguments satisfy ranges.

Main flow: read each line → JSON decode → validate schema → normalize timestamp → sort accepted events → apply failure-burst rule → apply admin-success rule → serialize report.

Alternate flow: empty file returns a valid zero-count report.

Error flow: file not found returns a useful message and nonzero exit status.

Row-level exception flow: bad JSON or missing fields increments rejected_rows and records line number without executing the content.

Postcondition: an explicit output file exists only after successful report serialization.

Reader lab

Review the material above. Circle anything ambiguous. Identify at least one requirement ID and one way to prove it. Write your revision below.

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________

_________________________________________________________________
