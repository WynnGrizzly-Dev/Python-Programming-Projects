# Week 3: Build a multiplication grid and quiz.
size = 6
max_tries = 2

print("Multiplication grid")
for row in range(1, size + 1):
    for column in range(1, size + 1):
        print(f"{row * column:4}", end="")
    print()

table = 4
print(f"\nPractise the {table} times table.")
correct_answers = 0
first_try_correct = 0
later_try_correct = 0

for number in range(1, size + 1):
    expected = table * number

    for attempt in range(1, max_tries + 1):
        answer = input(f"{table} x {number} = ").strip()

        if answer == str(expected):
            print("Correct!")
            correct_answers += 1

            if attempt == 1:
                first_try_correct += 1
            else:
                later_try_correct += 1

            break
        elif attempt < max_tries:
            remaining = max_tries - attempt
            print(f"Not quite. Attempts left: {remaining}")
        else:
            print("The correct answer is", expected)

print("\nQuiz results")
print(f"Correct: {correct_answers} out of {size}")
print(f"  First try:  {first_try_correct}")
print(f"  Later try:  {later_try_correct}")
print(f"To practise again: {size - correct_answers}")