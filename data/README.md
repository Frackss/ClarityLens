# Dataset provenance

Source: the user's `ClarityLens_Synthetic_Reflections_120.xlsx`, supplied December 8, 2026. The proposal also links the [team workbook](https://docs.google.com/spreadsheets/d/1HORyciOvbfRqhuH3pny9132cSzrANDFobIUhZlrEmEg/edit).

The source's Reflections, Course Content, and Draft Labels sheets were extracted without changing their text into matching CSV and JSON files. There are 120 fictional reflections, 12 prototype objectives and 120 provisional labels. No real student records are included. These fixtures are not 120 verified people; the proposal describes 20 fictional students over six weeks, but the workbook exposes record IDs rather than independent student identities.

Draft labels are preserved for audit, not treated as gold-standard human adjudication. Four planted six-record patterns occur in weeks 1–4. Weeks 5–6 contain typical and hard cases without those planted groups. The simplified objectives reflect the team's interpretation of course modules, not an official syllabus.

`human_review_template.csv` contains the original reflection and blank independent-review columns. Reviewers should be blinded to predictions and original draft labels. Populate reviewer labels separately, record disagreements, then adjudicate. Suggested signals: understood, confused, cannot_apply, unclear, off_topic. Record a separate route: eligible or review, with a reason. Never claim the blank template is completed human validation.
