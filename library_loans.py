# Week 6: Use collections to track library loans.
# Each tuple holds the borrower and the title for one loan.
loans = [
    ("Maya", "Python After Hours"),
    ("Leo", "The Case of the Missing Data"),
    ("Maya", "Adventures in the Terminal"),
    ("Nina", "The Case of the Missing Data"),
    ("Maya", "The Case of the Missing Data"),
]

unique_titles = set()
loans_per_person = {}
loans_per_title = {}

print("After Hours at the Campus Library")
for borrower, title in loans:
    print(f"{borrower} checked out {title}.")
    unique_titles.add(title)

    if title in loans_per_title:
        loans_per_title[title] += 1
    else:
        loans_per_title[title] = 1

    if borrower in loans_per_person:
        loans_per_person[borrower] += 1
    else:
        loans_per_person[borrower] = 1

print("\nCheckouts by reader")
for borrower in loans_per_person:
    print(f"{borrower}: {loans_per_person[borrower]}")

print("\nCheckouts by book")
for title in loans_per_title:
    print(f"{title}: {loans_per_title[title]}")

print("\nNumber of different titles:", len(unique_titles))
print("Most recent two loans:", loans[-2:])

trial_loans = loans.copy()
trial_loans.append(("Jules", "The File Cabinet Files"))
print("Original number of loans:", len(loans))
print("Number after adding to the copy:", len(trial_loans))