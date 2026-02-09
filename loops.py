numbers = [12, 45, 2, 67, 88, 34, 91, 10, 5]
total_even = 0

# Your loop goes here
for num in numbers:
    if num %2 == 0:
        total_even+=num

print(f"The sum of even numbers is: {total_even}")
total_even = 0
for i in range(len(numbers)):
    if numbers[i]%2==0:
        total_even+=numbers[i]
print(f"The sum of even numbers is: {total_even}")
n=0
total_even = 0
while n < len(numbers):
    if numbers[n] % 2 == 0 :
        total_even += numbers[n]
    n += 1
print(f"The sum of even numbers is: {total_even}")




# Exercise 3: The "Stop" Watch
# Concept: The while loop and handling user input based on a condition.

# Task: Write a program that continuously asks the user to enter a number. The program should keep a running total of the numbers entered. The loop should continue indefinitely until the user types the exact word "stop". Once they type "stop", print the final total and end the program.

# Hint: You need to check if the input is "stop" before you try to convert it to an integer for adding.

# Example Interaction:

# Enter a number (or 'stop' to finish): 10
# Enter a number (or 'stop' to finish): 5
# Enter a number (or 'stop' to finish): 2
# Enter a number (or 'stop' to finish): stop
# Final Total: 17
total = 0
number = input("Enter a number (or 'stop' to finish)")
while number.lower() !='stop':
    try:
        total += int(number)
        number = input("Enter a number (or 'stop' to finish)")
    except ValueError:
        print(f"Oops! '{number}' is not a valid integer. Try again.")
        number = input("Enter a number (or 'stop' to finish)")

    
print(f"Final total :{total}")

# vowels = 'aeiou'
# sentence = input('Enter a sentence: ').lower()
# count = 0
# for char in sentence:
#     if char in vowels:
#         count += 1
# print(f"Number of vowels found:{count}")


# Exercise 1: The Uppercase Filter
# Goal: Transform and filter strings.

# Task: You have a list of fruit names. Create a new list that contains the fruits with more than 5 letters, and convert them all to UPPERCASE.

fruits = ["apple", "banana", "kiwi", "mango", "cherry", "strawberry"]

# Expected Output: ['BANANA', 'CHERRY', 'STRAWBERRY']
moreThan5Words =[word for word in fruits if len(word) > 5 ]
lengths =[len(word)for word in fruits if len(word)>5]
lessThan5Words = [word for word in fruits if len(word) <= 5]
lengthLessThan5OrEqual = [len(word) for word in fruits if len(word)<=5]

print(moreThan5Words)
print(lengths)
print(lessThan5Words)
print(lengthLessThan5OrEqual)




# Exercise 2: Identify the Multiples
# Goal: Use conditional logic (if).

# Task: Create a list of all numbers between 1 and 100 (inclusive) that are divisible by both 3 and 7.

# Hint: Use range(1, 101) and the modulo operator %.

# Expected Output: [21, 42, 63, 84]
divisiblebyBoth3And7 = [number for number in range(1,101) if number % 21 == 0 ]
print(divisiblebyBoth3And7)



# Ready for Exercise 3?
files = ["program.py", "test.py", "script.py", "data.py"] 
# Create a new list that removes the .py from each name.

newList = [word[:-3] for word in files]
print(files)
print(newList)



# Exercise 4: Positive or Negative Labels
# Goal: Use if-else inside a comprehension.

# Task: Given a list of temperatures, create a new list that replaces each number
# with the string "Above Freezing" if the temp is greater than 0, and "Freezing" if it is 0 or below.

temps = [12, -5, 0, 8, -2, 15]

# Hint: Remember that for if-else, the logic moves to the front of the comprehension.

# Ex Output: ['Above Freezing', 'Freezing', 'Freezing', 'Above Freezing', 'Freezing', 'Above Freezing']
literalTemps = ['above freezing' if number > 0 else 'Freezing' for number in temps]
print(temps)
print(literalTemps)