from datetime import datetime

def calculate_priority(date):
    today = datetime.today()
    task_date = datetime.strptime(date, "%Y-%m-%d")

    days_left = (task_date - today).days

    if days_left <= 2:
        return "High"
    elif days_left <= 5:
        return "Medium"
    else:
        return "Low"