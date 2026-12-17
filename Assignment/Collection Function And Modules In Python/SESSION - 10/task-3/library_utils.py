
LOAN_DAYS = 14


def days_late(issue_day, return_day):
    days_kept = return_day - issue_day

    if days_kept > LOAN_DAYS:
        return days_kept - LOAN_DAYS
    else:
        return 0


def fine_amount(late_days, per_day=2):
    return late_days * per_day


def issue_book(register, member, title, issue_day):
    book = {
        "member": member,
        "title": title,
        "issue_day": issue_day
    }

    register.append(book)


def books_of(register, member):
    return [
        book["title"]
        for book in register
        if book["member"] == member
    ]
