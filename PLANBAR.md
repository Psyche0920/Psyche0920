# Planbar · Scheduling a substitute

**2nd place, KI Hackathon Heilbronn** · Team prototype · [Back to portfolio](README.md)

A teacher calls in sick. A German B1 class starts tomorrow at 09:00. Can the school find cover without changing the room or asking students to reschedule?

This fictional example illustrates how Planbar handles a last-minute schedule change. [View the demo and source code](https://github.com/SinYita/KI-Hackathon-Heilbronn#readme).

## A booking can change while a request is open

| Time | Action | Result |
| --- | --- | --- |
| 09:00 | The teacher requests cover. | Planbar filters by qualification, availability and existing commitments. |
| 09:10 | An eligible substitute accepts. | The original teacher still holds the class until approval. |
| 09:15 | Someone books the substitute for another course at the same time. | The proposal is now out of date. |
| 09:20 | An administrator tries to approve the request. | A fresh conflict check prevents the transfer. The request remains pending. |

If the slot is still free at approval, the class and its planned teaching units transfer together. The timetable and workload totals reflect the same decision.

## How a class gets on the timetable

```mermaid
flowchart TD
    A[Course request] --> B[Extract course details]
    C[Excel import] --> D[Validate input]
    B --> D
    D --> E[Find feasible schedules]
    E --> F[Administrator selects a proposal]
    F --> G{Are the bookings still valid?}
    G -->|Yes| H[Save the schedule in SQLite]
    G -->|No| E
```

| Layer | Design decision |
| --- | --- |
| Input | The Node.js service can use the Codex SDK to extract course details. A local parser supports the demo. Staff can also upload a workbook. |
| Optimization | Python and OR-Tools CP-SAT enforce scheduling constraints. Among feasible assignments, the solver balances teaching loads against annual targets. Exceeding a target triggers a warning. |
| Publication | The server checks the current timetable again before saving. Only an administrator can publish a schedule. |
| Testing | Tests cover conflicting bookings, competing replies, duplicate approvals and changes to teacher availability. |

The prototype relies on recorded qualifications and closures. Staff still need to verify room equipment, capacity and any exceptions missing from the calendar.
