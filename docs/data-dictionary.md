# Data Dictionary

The public workbook contains fictional records. These fields are included to show the structure and calculation logic without using operational data.

## Settings

| Field | Purpose |
| --- | --- |
| Reporting date | Date used to calculate current PM and work-order status |
| Due-soon window | Number of days before a PM due date that triggers an upcoming alert |

## Assets

| Field | Purpose |
| --- | --- |
| Asset ID | Unique equipment identifier |
| Equipment name | Plain-language equipment description |
| Category | Equipment or system grouping |
| Location | Assigned work area or site |
| Owner | Person responsible for the record |
| Criticality | High, medium, or low operational importance |
| Asset status | Active or retired |
| ID check | Formula check for duplicate asset IDs |

## PM Schedule

| Field | Purpose |
| --- | --- |
| PM ID | Unique preventive-maintenance identifier |
| Asset ID | Link to the asset register |
| Service task | Work required at the recurring interval |
| Interval (days) | Calendar days between services |
| Last service | Most recent completed service date |
| First due | Initial due date when no service history exists |
| Next due | Calculated service date |
| Days to due | Difference between next due and reporting date |
| Schedule status | Overdue, due today, due soon, scheduled, inactive, or check data |
| Asset check | Confirms that the asset exists and is active |

## Work Orders

| Field | Purpose |
| --- | --- |
| WO ID | Unique work-order identifier |
| Asset ID | Link to the asset register |
| Type | Preventive or corrective work |
| Description | Summary of the maintenance performed |
| Priority | High, medium, or low |
| Opened date | Date the work order was opened |
| Target date | Planned completion date |
| Closed date | Actual completion date |
| Assigned to | Person responsible for the job |
| Labor hours | Recorded maintenance labor |
| Labor rate | Cost per labor hour |
| Parts cost | Material cost recorded for the job |
| Downtime hours | Equipment downtime attributed to the job |
| Total cost | Labor hours × labor rate + parts cost |
| WO status | Open, overdue, closed, future, or check data |
| Data check | Validation for IDs, dates, required fields, and nonnegative values |

## Dashboard calculations

- **Active assets:** active records with valid, unique asset IDs.
- **Open work orders:** open plus overdue work orders.
- **On-time closure rate:** closed work orders completed on or before their target date divided by all closed work orders.
- **Closed job cost:** total cost for closed work orders.
- **Closed downtime:** downtime hours for closed work orders.
- **Data issues:** PM data checks, work-order data checks, and duplicate asset IDs.
