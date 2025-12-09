#TASK 1 – BASIC WHILE LOOP
#Create a while loop that prints numbers from 1 to 10.
X = 1
while X <=10:
    print(X)
    X += 1
#-------------------------------------------
#TASK 2 – COUNTDOWN WHILE LOOP
#Use a while loop to count down from 10 to 0 and print “Blast off!” at the end.
x = 10
while x>=0:
    print(x)
    x -= 1
print("Blast off!") 
#-------------------------------------------
#TASK 3 – WHILE LOOP USER INPUT SUM
#Ask the user for numbers repeatedly.
#Stop only when they type 0.
#Print the sum of all numbers entered (excluding zero).
sum_total = 0
number= int(input("Enter a number (or 0 to stop): "))
while number !=0: 
    sum_total += number
    number = int(input("Enter another number (or 0 to stop): "))
print("The sum of all numbers entered is:", sum_total)
#-------------------------------------------
#TASK 4 – WHILE LOOP PASSWORD CHECK
#Ask the user to enter a password.
#Repeat until they enter “python123”.
#Print “Access granted”.
password = ""
while password != "python123":
    password = input("Enter the password: ")                
print("Access granted")
#-------------------------------------------
#TASK 5 – BASIC FOR LOOP
#Using a for loop, print each item in the list:
#["apple", "banana", "cherry", "orange"]
fruits = ["apple", "banana", "cherry", "orange"]
for fruit in fruits:
    print(fruit)
#-------------------------------------------
#TASK 6 – FOR LOOP WITH RANGE
#Print all even numbers from 2 to 20 using range().
for num in range(2, 21, 2):
    print(num)
#-------------------------------------------
#TASK 7 – STRING ITERATION
#Given text = "Python"
#Print every letter on a new line.
text = "Python"
for letter in text:
    print(letter)
#-------------------------------------------
#TASK 8 – LOOP + IF CONDITION
#Given numbers = [3, 10, 6, 15, 2, 9]
#Print only numbers greater than 5.
numbers = [3, 10, 6, 15, 2, 9]
for number in numbers:
    if number > 5:
        print(number)
#-------------------------------------------
#TASK 9 – TOTAL WITH LOOP
#Using a for loop, calculate the total of:
#[5, 12, 18, 3, 9]
values = [5, 12, 18, 3, 9]
total = 0
for value in values:
    total += value
print("Total:", total)
#-------------------------------------------
#TASK 10 – PRINT A 3×3 SQUARE
#Using nested loops, print:
#***
#***
#***
for row in range(3):
    for column in range (3):
        print("*", end ="")
    print()
#-------------------------------------------
#TASK 11 – LOOP WITH BREAK
#Keep asking user for numbers.
#Stop if they enter a negative number.
#Print “Stopped”.
while True:
    number = int(input("Enter a number (negative to stop): "))
    if number < 0:
        print("Stopped")
        break
#-------------------------------------------
#TASK 12 – LOOP WITH CONTINUE
#Loop through numbers 1–20.
#Print all numbers except multiples of 4.
for num in range(1,21):
    if num %4 ==0:
        continue
    print (num)
#-------------------------------------------
#TASK 13 – REWRITE WHILE LOOP AS FOR LOOP
#Rewrite:
#i = 1
#while i <= 5:
#print(i)
#i += 1
for i in range (1,6):
    print(i)
#-------------------------------------------
#TASK 14 – MENU WITH WHILE LOOP
#Create a program:
#1. Say Hello
#2. Show a number
#3. Exit
#Repeat until user chooses 3.
while True:
    print("\n---Menu---")
    print("1. Say Hello")
    print("2. Show a number")
    print("3. Exit")
    choice = input("Choose an option (1-3): ")
    
    if choice == "1":
        print("Hello!")
    elif choice == "2":
        print("Here is a number: 42")
    elif choice == "3":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")
#-------------------------------------------
#TASK 15 – FILTER NAMES
#Given:
#students = ["Ali", "Burak", "Sofia", "Aisha", "Tom"]
#Print only names that start with 'A'.
students = ["Ali", "Burak", "Sofia", "Aisha", "Tom"]
for name in students:
    if name.startswith("A"):
        print(name)
#-------------------------------------------
#TASK 16 – SUM + AVERAGE
#Given:
#scores = [70, 80, 85, 90, 75]
#Print:
#- total
#- average
scores = [70, 80, 85, 90, 75]
total = sum(scores)
average = total / len(scores)
print("Total:", total)
print("Average:", average)
#-------------------------------------------
#TASK 17 – COUNT LETTERS
#Count how many times "a" appears in:
#sentence = "Banana is an amazing fruit"
sentence = "Banana is an amazing fruit"
count_a= 0
for letter in sentence:
    if letter.lower() == "a":
        count_a +=1
        print("The letter 'a' appears", count_a, "times.")
#-------------------------------------------
#TASK 18 – AGE FILTER
#Given:
#ages = [12, 25, 17, 30, 18, 14]
#Print only ages 18 or older.
ages = [12, 25, 17, 30, 18, 14]
for age in ages:
    if age >=18:
        print(age)
#-------------------------------------------
#TASK 19 – BUILD VOWEL STRING
#Extract vowels from:
#word = "developer"
#and build a new string.
word = "developer"
vowels ="aeiou"
vowel_string = ""
for letter in word:
    if letter in vowels:
        vowel_string += letter
print("Vowel in the word:", vowel_string)
#-------------------------------------------
#TASK 20 – MINI PROJECT
#Ask user for 5 numbers → store in list.
#Print:
#- highest
#- lowest
#- sum
#- numbers greater than average
while True:
    numbers = input("Enter 5 numbers separated by spaces: ")
    number_list = [int(num) for num in numbers.split()]
    if len(number_list) == 5:
        break
    highest = max(number_list)
    lowest = min(number_list)
    total_sum = sum(number_list)
    average = total_sum / len(number_list)
    greather_than_average = [num for num in number_list if num > average] 
print("Highest number:", highest)
print("Lowest number:", lowest)         
print("Sum of numbers:", total_sum)
print("Numbers greater than average:", greather_than_average)
