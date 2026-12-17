from datetime import date, timedelta

DUE_SOON_DAYS=7
INACTIVE_AFTER_DAYS = 30

def status_of(member) -> str:
    today = date.today()


    if member.expires_on <=today-timedelta(days=INACTIVE_AFTER_DAYS):
        return "inactive"


    if member.expires_on <= today + timedelta(days=DUE_SOON_DAYS):
        return "due_soon"


    return "active"