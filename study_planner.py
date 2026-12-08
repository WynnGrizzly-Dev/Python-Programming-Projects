# Week 5: Build a study planner with functions.

def add_minutes(total, minutes):
    return total + minutes


def minutes_left(total, target):
    if total >= target:
        return 0
    return target - total


def show_session(topic, minutes):
    print(f"{topic}: {minutes} minutes")


def record_session(total, topic, minutes=25):
    show_session(topic, minutes)
    return add_minutes(total, minutes)


def show_summary(total, target=90):
    print("\nStudy summary")
    print("Total minutes:", total)
    print("Daily target:", target)
    print("Minutes left:", minutes_left(total, target))


total = 0
total = record_session(total, "Reading", 30)
total = record_session(total, "Functions", 35)
total = record_session(total, "Practice")

show_summary(total, target=100)