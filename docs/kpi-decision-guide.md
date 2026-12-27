# KPI Decision Guide

This guide turns the dashboard into a short management review. The workbook uses fictional records, so the examples below do not describe a real organization, equipment set, or readiness condition.

## Start with data quality

Review **Data issues** before interpreting any other metric. Duplicate asset IDs, invalid dates, missing owners, or incomplete cost fields can make a clean-looking dashboard misleading.

**Decision:** Assign each issue to an owner and correct the source record before using the affected metric for a staffing, cost, or priority decision.

## Weekly decision table

| Metric | Management question | What to examine | Practical next action |
| --- | --- | --- | --- |
| Overdue preventive maintenance | Which scheduled tasks now create the most risk? | Criticality, days overdue, asset status, and whether required parts or access are available | Confirm the work is still required, assign an owner and date, and escalate the constraint if the date cannot be met |
| Open work orders | Is the backlog growing faster than the team can close it? | New work versus closures, age, priority, and assigned owner | Rebalance work, remove duplicates, and separate capacity problems from parts or access delays |
| Overdue work orders | Which jobs missed a committed date, and why? | Target date, priority, age, responsible owner, and blocker | Set a revised date with a named owner and record the blocker so recurring causes can be addressed |
| On-time closure rate | Are commitments realistic and being met? | Mix of preventive and corrective work, priority, and target-date quality | Review repeated misses by cause; do not improve the rate by setting dates that are deliberately easy |
| Closed job cost | Where did completed maintenance consume the most resources? | Labor hours, labor rate, parts cost, work type, and asset | Investigate outliers and recurring high-cost assets; confirm that all cost fields are complete before comparing assets |
| Closed downtime | Which completed jobs had the greatest operating effect? | Downtime hours, asset criticality, failure type, and time waiting for parts or access | Separate active repair time from delay time and address the largest controllable source |
| Priority distribution | Does the priority mix match the actual work risk? | High-priority share, age by priority, and repeated emergency work | Check whether priority definitions are being applied consistently and whether recurring emergencies need preventive action |
| Asset status and criticality | Are resources focused on assets that still matter? | Active versus retired status, criticality, backlog, and upcoming service | Correct stale records and use criticality to sequence work when capacity is constrained |

## Five-step weekly review

1. Clear or assign every data-quality issue.
2. Review overdue preventive maintenance on high-criticality assets.
3. Review overdue and aging work orders, starting with unassigned jobs.
4. Compare closures with new work to determine whether the backlog is improving.
5. Assign each exception an owner, next action, and review date.

## Example using fictional data

Assume the dashboard shows 18 open work orders, including 6 overdue, while 4 work orders closed during the week. The open count alone does not show whether the system is improving. The reviewer should compare new work with closures, then examine the age, priority, and blocker for each overdue job.

If 4 of the 6 overdue jobs are waiting for the same part, the decision is not simply to ask technicians to work faster. The useful action is to resolve the shared supply constraint, confirm revised completion dates, and determine whether stocking or sourcing rules should change.

## Reproduce the backlog example

Run [the example](../examples/weekly_review.py) from the repository root using Python 3.10 or later:

```text
python3 examples/weekly_review.py
Backlog: 16 opening + 6 new - 4 closed = 18 ending
Overdue at close of week: 6
  Inspection access: 1
  Shared replacement part: 4
  Unrecorded: 1
```

The opening count is the backlog just before the first day. New work and closures include both dates in the review window. A job open at the end of the last day counts as overdue if its target date is earlier than that day. The example assumes one row per work order, a known end-of-week blocker where recorded, and no reopens or cancellations. It runs independently of the Excel workbook.

## Guardrails

- These metrics are management signals, not universal performance standards.
- Thresholds should reflect equipment criticality, operating requirements, staffing, and the cost of delay.
- A favorable rate can still hide an important exception. Review high-risk individual records as well as totals.
- Do not publish real asset identifiers, locations, personnel data, contract information, or readiness details in a public portfolio.
