#QUE1-Even or Odd Function -->Write a function is_even(n) that returns "Even" if the number is even, otherwise "Odd".
def is_even(num):
    if num % 2 == 0:
        return f"{num} is even"
    else:
        return f"{num} is odd"

num1 = int(input("Enter number: "))
print(is_even(num1))

#QUE2-Largest of Two Numbers --> Write a function largest(a, b) that returns the larger number.
def is_largest(num1,num2):
    if num1>num2:
        return f"{num1} is greater than {num2}"
    else:
        return f"{num2} is greater than {num1}"
num1=int(input("enter 1st number: "))
num2=int(input("enter 2nd number: "))
print(is_largest(num1,num2))   

#QUE3-Print Numbers-->Write a function print_numbers(n) that prints numbers from 1 to n using a loop.
def print_no(a):
    for i in range(1,a+1):
        print(i)
a=int(input("enter number for printing:  "))
print_no(a)        

#QUE4-Sum of Numbers--->Write a function sum_n(n) that returns the sum of numbers from 1 to n.
def sum_no(b):
    sum=0
    for i in range(1,b+1):
        sum+=i
    print("sum of numbers:",sum)
b=int(input("enter number for summation: "))
sum_no(b)    

#QUE5-Multiplication Table-->Write a function table(n) that prints the multiplication table of n from 1 to 10.
def multiplication(c):
    for i in range (1,11):
        print(f"{c} * {i} = {c*i}")
c=int(input("enter number for multiplication: "))
multiplication(c)      

#QUE6-Count Even Numbers-->Write a function that takes a list and returns how many even numbers it contains.
my_list=[]
n=int(input("how many elemnets you want in list: "))
for i in range(n):
    a=int(input("enter number: "))
    my_list.append(a)

def count_even(numbers):
    count=0
    for num in numbers:
        if num % 2==0:
            count+=1
    return count

result=count_even(my_list)
print("my list is:" , my_list)
print("total even numbers in my list: ",result)

#QUE7-Find Maximum-->Without using max(), write a function that returns the largest number in a list.
my_list=[]
n=int(input("how many elemnets you want in list: "))
for i in range(n):
    a=int(input("enter number: "))
    my_list.append(a)
def find_max(numbers):
    largest=numbers[0]
    for num in numbers:
        if num > largest:
            largest=num
    return largest
result=find_max(my_list)
print("my list is: ",my_list)
print("largest number in a list: ",result)        

#QUE8-FizzBuzz --> Write a function that prints numbers from 1 to 100.
#If divisible by 3, print "Fizz". and If divisible by 5, print "Buzz". and If divisible by both, print "FizzBuzz".
def Fizzbuzz():
    for i in range(1,101):
      if i % 3 ==0:
        print(f"{i}=fizz")
      elif i% 5 ==0:
          print(f"{i}=buzz")
      elif i % 3 == 0 and i % 5 ==0:
        print(f"{i}= fizzbuzz")
      else:
        print(f"{i} = noraml number")        
Fizzbuzz()

#QUE9-Palindrome Checker-->Write a function that returns True if a string is a palindrome.
string=input("enter string: ")
def is_palindrome():
   if string == string[::-1]:
      print(f"{string} is palindrome")
   else:
      print(f"{string} is not palindrome")  
is_palindrome()      

#QUE10-Count Vowels -->Write a function that counts the vowels in a string.
string=input("enter string: ")
def count_vowel():
    count=0
    for i in string.lower():
        if(i in "aeiou"):
            count+=1
    return count
result=count_vowel()
print("number of vowles in string is :", result )

#QUE11-Second Largest Number --> Write a function that returns the second largest number in a list without using sort().
numbers = [50, 20, 40, 10, 30]
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] > numbers[j]:
            temp = numbers[i]
            numbers[i] = numbers[j]
            numbers[j] = temp
print("Ascending order:", numbers)
print("Second largest number:", numbers[-2])

#QUE12-Guessing Game --->Generate a random number between 1 and 10. Keep asking the user to guess until they get it right.
import random

def guessing_game():
    random_num = random.randint(1, 10)
    while True:
        guess = int(input("Guess a number between 1 and 10: "))

        if guess == random_num:
            print("Congratulations! You guessed the correct number.")
            break
        elif guess < random_num:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")
guessing_game()

#QUE13- Write a function grade(marks) that:
marks = int(input("Enter your marks: "))
def grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"
result = grade(marks)
print("Your grade is:", result)