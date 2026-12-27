"""Reconcile a weekly maintenance backlog using fictional work orders only."""

from collections import Counter
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class WorkOrder:
    opened: date
    due: date
    closed: date | None = None
    blocker: str | None = None


@dataclass(frozen=True)
class Review:
    opening: int
    opened: int
    closed: int
    ending: int
    overdue: int
    blockers: tuple[tuple[str, int], ...]


def review_week(orders: list[WorkOrder], start: date, end: date) -> Review:
    """Use inclusive activity dates and count only earlier due dates as overdue."""
    if start > end:
        raise ValueError("The review start must be on or before the end date.")

    opening = opened = closed = ending = overdue = 0
    blockers: Counter[str] = Counter()

    for order in orders:
        if order.closed is not None and order.closed < order.opened:
            raise ValueError("A work order cannot close before it opens.")

        if order.opened < start and (order.closed is None or order.closed >= start):
            opening += 1
        if start <= order.opened <= end:
            opened += 1
        if order.closed is not None and start <= order.closed <= end:
            closed += 1
        if order.opened <= end and (order.closed is None or order.closed > end):
            ending += 1
            if order.due < end:
                overdue += 1
                blockers[order.blocker or "Unrecorded"] += 1

    if opening + opened - closed != ending:
        raise ValueError("Opening backlog plus new work minus closures does not tie to ending backlog.")

    return Review(opening, opened, closed, ending, overdue, tuple(sorted(blockers.items())))


def demo_orders() -> list[WorkOrder]:
    # Artificial dates and blockers for a generic operating environment.
    def dec(day: int) -> date:
        return date(2026, 12, day)

    waiting = [WorkOrder(dec(9), dec(day), blocker="Shared replacement part") for day in (15, 16, 17, 18)]
    other_overdue = [
        WorkOrder(dec(10), dec(19), blocker="Inspection access"),
        WorkOrder(dec(10), dec(19)),
    ]
    carryover = [WorkOrder(dec(10), dec(20)) for _ in range(6)]
    closures = [WorkOrder(dec(11), dec(19), closed=dec(day)) for day in (14, 16, 18, 20)]
    new_work = [WorkOrder(dec(day), dec(24)) for day in (14, 15, 16, 17, 19, 20)]
    return waiting + other_overdue + carryover + closures + new_work


def main() -> None:
    result = review_week(demo_orders(), date(2026, 12, 14), date(2026, 12, 20))
    print(f"Backlog: {result.opening} opening + {result.opened} new - {result.closed} closed = {result.ending} ending")
    print(f"Overdue at close of week: {result.overdue}")
    for name, count in result.blockers:
        print(f"  {name}: {count}")


if __name__ == "__main__":
    main()
