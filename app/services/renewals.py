from datetime import date, timedelta

PLAN_DAYS = {"monthly":30, "annual":365}

def renew(member):

    start = max(member.expires_on,
date.today())
    member.expires_on = start + timedelta(days=PLAN_DAYS[member.plan])    