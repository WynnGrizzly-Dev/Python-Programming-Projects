# Week 4: Keep asking for marks and handle common mistakes.
print("Grade calculator")
print("Enter a whole number from 0 to 100, or type 'done'.")

mark_count = 0
total = 0
passes = 0
invalid_count = 0

while True:
    answer = input("Mark: ").strip().lower()
    if answer == "done":
        break

    try:
        mark = int(answer)
    except ValueError:
        print("Please enter a whole number.")
        invalid_count += 1
        continue

    if mark < 0 or mark > 100:
        print("The mark must be from 0 to 100.")
        invalid_count += 1
        continue

    mark_count += 1
    total += mark

    if mark >= 40:
        passes += 1
        print("Pass")
    else:
        print("Below pass")

print("\nInvalid entries:", invalid_count)

if mark_count == 0:
    print("No marks were entered.")
else:
    average = total / mark_count
    print("Marks entered:", mark_count)
    print("Number of passes:", passes)
    print(f"Average: {average:.1f}")