def days_late(issue_day, return_day):
    days_kept = return_day - issue_day

    if days_kept > 14:
        return days_kept - 14
    else:
        return 0


def fine_amount(late_days, per_day=2):
    return late_days * per_day