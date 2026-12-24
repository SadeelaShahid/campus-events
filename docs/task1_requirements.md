# Task 1: Requirements

## Requirements register
| ID | Type | Requirement | Source in scenario |
|---|---|---|---|
| FR-01 | Functional | Student can view events that have free seats. | view available events |
| FR-02 | Functional | Student can register for an event. | register for an event |
| FR-03 | Functional | Student can cancel a registration. | cancel a registration |
| FR-04 | Functional | Administrator can add an event with title and capacity. | administrator add an event |
| FR-05 | Functional | System rejects empty names and invalid event IDs. | validate input |
| FR-06 | Functional | System rejects duplicate registrations and registrations for full events. | prevent invalid registrations |
| NFR-01 | Non-functional | System gives clear feedback. | clear feedback |
| NFR-02 | Non-functional | Code is modular and maintainable. | lab CLO-5 |

## Vague requirements rewritten
| Vague | Measurable | Verification |
|---|---|---|
| Give clear feedback. | Every register/cancel action prints one success message or one "Error:" message with the reason; no traceback is shown. | Try each valid and invalid case in the CLI. |
| Validate input. | Names/titles that are empty or over 60 characters, unknown IDs and capacity below 1 are rejected without changing data. | pytest boundary tests. |

## Ambiguity
"Duplicate registration" does not say how a student is identified. Two students can share a name.
Question: Should a registration number identify the student?
Prototype assumption: the name identifies the student, ignoring case and extra spaces.

## Backlog (MoSCoW)
| ID | Priority | User story | Reason (Must only) |
|---|---|---|---|
| US-01 | Must | As a student, I want to view events so that I can choose one. | Needed before registering. |
| US-02 | Must | As a student, I want to register so that I get a seat. | Main purpose of the system. |
| US-03 | Must | As a student, I want to cancel so that my seat is freed. | Required by the scenario. |
| US-04 | Must | As an admin, I want to add events so that students can join them. | Without events nothing can be booked. |
| US-05 | Must | As a student, I want invalid requests rejected so that records stay correct. | Required by the scenario. |
| US-06 | Should | As an admin, I want a PIN so that others cannot add events. | |
| US-07 | Could | As a student, I want data saved after closing the app. | |
| US-08 | Won't | As a student, I want a graphical interface. | |
