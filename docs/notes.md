# Design, Security and Testing Notes

## Design choice (Task 2)
Single Responsibility Principle: models.py holds data, service.py holds rules,
main.py handles input/output. So the rules can be tested without the keyboard.

## AI review (Task 2)
Accepted: compare names with casefold() and collapse spaces, so "Ali" and " ali " are one student.
Rejected: adding an SQLite database. The scenario asks for a small prototype; EventService
keeps data in a dictionary and a database adds setup code that no requirement needs.

## Defect (Task 3)
Defect (added on purpose, from the exam paper): capacity check used ">" instead of ">=".
Effect: one extra student could register in a full event.
Fix: len(event.students) >= event.capacity. Test: test_capacity_limit.

## What coverage does not prove
Coverage shows a line ran, not that it is correct. With ">" the capacity line still runs;
only a test that registers one student beyond capacity exposes the bug.

## Security review (Task 4)
1. Anyone could add events. Fix: admin PIN read from CAMPUS_ADMIN_PIN (not stored in code).
2. Unsafe input (very long text, control characters). Fix: clean_text() validates it.
3. CI token permissions. Fix: workflow limited to "contents: read".
Limitation: cancellation is not authenticated; anyone who knows a name can cancel it.

## AI-use declaration
I used an AI assistant (Claude) to draft the requirements, code, tests, documentation and
CI workflow. I manually verified: ______________________ by ______________________
