# Maintenance Management Dashboard

An Excel workbook I built to keep equipment records, preventive maintenance schedules, and work orders in one place. The public version uses fictional data so the workbook can be reviewed without exposing operational information.

![Dashboard preview](images/dashboard-preview.svg)

## What it tracks

- Equipment and asset ownership
- Asset status and criticality
- Recurring preventive maintenance
- Upcoming and overdue service
- Corrective and preventive work orders
- Labor, parts, total cost, and downtime
- Data-quality checks for duplicate or incomplete records

## Dashboard

The dashboard summarizes:

- Active assets
- Overdue preventive maintenance
- Open and overdue work orders
- On-time closure rate
- Closed work-order cost
- Closed downtime
- Data issues
- PM status, work-order status, and priority distribution

The reporting date and due-soon window are controlled from the **Settings** tab. Changing either value updates the formulas and dashboard.

## Workbook tabs

| Tab | Purpose |
| --- | --- |
| Start Here | Instructions, color conventions, and limitations |
| Dashboard | KPI summary and editable charts |
| Assets | Equipment register and duplicate-ID check |
| PM Schedule | Recurring service dates and schedule status |
| Work Orders | Job status, labor, parts, downtime, and total cost |
| Settings | Reporting date and due-soon threshold |

## How to use it

1. Open the workbook in Excel desktop.
2. Update the reporting date and alert window on the **Settings** tab.
3. Enter equipment information on **Assets**.
4. Add recurring services to **PM Schedule**.
5. Record maintenance jobs on **Work Orders**.
6. Review the **Dashboard** for current priorities and exceptions.

Blue text identifies manual inputs. Gray cells contain formulas. Each register includes 200 prepared rows.

## Current limitations

This version uses calendar-based intervals. It does not include automated PM history synchronization, multi-user access controls, macros, or formal compliance certification.

## Files

- [Maintenance_Management_Portfolio_v0.2.xlsx](Maintenance_Management_Portfolio_v0.2.xlsx)
- [Dashboard preview](images/dashboard-preview.svg)
- [Data dictionary and calculation logic](docs/data-dictionary.md)
- [KPI decision guide](docs/kpi-decision-guide.md)

## Skills demonstrated

Excel workbook design, maintenance management, asset tracking, preventive maintenance, work-order control, KPI development, data validation, formula design, and operational reporting.
