numbers = [1, 2, 3, 4, 5]
total = 0
for n in numbers:
    total += n
average = total / len(numbers)
print("Numbers:", numbers)
print("Total:", total)
print("Average:", average)
if average > 3:
    print("Average is greater than 3")