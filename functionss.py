   #arguments
# 1. Positional Arguments
def student_details(name,age,course):
    print(f"Student Name: {name}\nAge: {age}\nCourse: {course}")
student_details("Varun", 22,"Python full stack")

# 2. Default Arguments
def employee_salary(name,Salary= 50000):
    bonus=(20/100)*Salary
    total_salary= Salary+bonus
    print(f"Employee Name: {name}\nSalary: {total_salary}")
employee_salary("Varun")
employee_salary("Ravi", 70000)

# 3. Keyword Arguments
def movie_info(movie_name,hero,rating):
    print(f"Movie Name: {movie_name}\nHero: {hero}\nRating: {rating}")
movie_info(rating=10.0,movie_name="JAI LAVA KUSHA",hero="MAN OF MASSES NTR")

    #filters
#even numbers
numbers = [12, 7, 5, 18, 20, 9, 14]
even = list(filter(lambda x: x%2 == 0 ,numbers))
print(even)
#passed students
marks = [25, 40, 89, 30, 75, 55, 18]
passed = list(filter(lambda x: x >= 35,marks))
print(passed)
#positive number
numbers = [-10, 15, -8, 20, 0, 35, -2]
pos = list(filter(lambda x: x>0,numbers))
print(pos)
#long words
words = ["cat", "elephant", "dog", "computer", "pen", "keyboard"]
word = list(filter(lambda x :len(x) > 5,words))
print(word)
#multiples of 5
numbers = [10, 12, 15, 18, 20, 23, 25, 31]
multiples = list(filter(lambda x : x%5==0,numbers))
print(multiples)

#reduce
from functools import reduce
#sum of numbers
numbers = [10, 20, 30, 40, 50]
sum = reduce(lambda x,y:x+y,numbers)
print(sum)
#product of numbers
numbers = [2, 3, 4, 5]
mul = reduce(lambda x,y:x*y,numbers)
print(mul)
#largest number
numbers = [45, 12, 98, 67, 21]
largest = reduce(lambda x,y:x if x>y else y,numbers)
print(largest)
#smallest number
numbers = [34, 8, 76, 12, 4, 91]
smallest = reduce(lambda x,y:x if x<y else y,numbers)
print(smallest)
#longest word
words = ["apple", "banana", "kiwi", "watermelon", "grapes"]
longest_word = reduce(lambda x,y:x if len(x)>len(y) else y,words)
print(longest_word)
#bonus challnge
numbers = [5, 10, 15, 20, 25, 30, 35, 40]
greater = list(filter(lambda x: x>20,numbers))
mul = list(map(lambda x:x*2,greater))
sum = reduce(lambda x,y : x+y,mul)
print(f"Filtered list:{greater}")
print(f"Mappped list:{mul}")
print(f"Final Sum:{sum}")

#hof
#  Division Calculator 
def divide(a,b):
    if b == 0:
        print("Cannot divide by zero")
        return
    print(a / b)

divide(10,0)

# Login System
def login(username,password):
        if username != "admin" or password != "python123":
            print("Invalid Credentials")
        else:
            print("Login sucessful")
            return
login("admin","python123")

# Age Validation
def register(age):
    if age < 18:
          print("Registration Faild")
    else:
         print("Registration Successful")
         return
register(22)

# Square Number
def square(number):
    square_lambda = lambda a  : a**2
    return square_lambda(number)
print(square(8))

# Largest Number usin ternary
def higher(a,b):
    higher = lambda x, y: x if x > y else y
    return higher(a, b)
print(higher(10, 35))

#even or odd
def even_or_odd(a):
    even_or_odd = lambda x: "even" if a%2 == 0 else "odd"
    return even_or_odd(a)
print(even_or_odd(9))

# grade calculation
def result(a):
     result = lambda x: "pass" if a >= 35 else "fail"
     return result(a)
print(result(67))

# Welcome Message
def greet(name, msg="welcome"):
    print(f"{msg} {name}")
print(greet("Alice"))

     
     
# Square Every Number
numbers = [2,4,6,8,10]
square_num = list(map(lambda x:x**2, numbers))
print(square_num)


#  Convert to Uppercase
names = ["rahul", "anita", "john", "kiran"]
name_upper = list(map(lambda x: x.upper(), names))
print(name_upper)

#adding 5 to the every number
marks = [60, 72, 81, 45, 90]
new_marks = list(map(lambda x: x + 5, marks))
print(new_marks)

#length of string
cities = ["Delhi", "Mumbai", "Chennai", "Hyderabad"]
city_lengths = list(map(len, cities))
print(city_lengths)

# Convert Celsius to Fahrenheit 
temperatures = [0,10,20,30,40]
temperature_to_fahrenheit = list(map(lambda x :  (x * 9/5) +32, temperatures))
print(temperature_to_fahrenheit)

#function
#The "Hype Man"
def hype_man(name,skill):
    print(f"Make some noise for {name}, the absolute master of {skill} !")
hype_man("Alex", "coding")

# 2. The Digital Bouncer
def check_age(age):
    if age >=18:
        print("Enjoy your ride")
    else:
        print("Sorry,may be next year")
check_age(18)

# 3. The Vowel Vacuum
def vowel_vacuum(text): 
    text = "Python is awesome"
    result = " "
    for i in text:
        if i in "aeiouAEIOU":
            pass
        else:
            result += i
    print(result)
vowel_vacuum("")

# 4. The Splurge Calculator
def calculate_total(cart_price):
    total = 0
    for price in cart_price:
        total = total+price
        if total > 100:
            total = total - 10
        print(f"Total amount to spend: ${total:.2f}")
calculate_total([25.50, 40.00, 50.00])

def emojify(sentence, emoji_dict):
    words = sentence.split()
    for i in range(len(words)):
        if words[i] in emoji_dict:
            words[i] = emoji_dict[words[i]]
    result = " ".join(words)
    print(result)
my_dict = {
    "happy": "😃",
    "pizza": "🍕",
    "python": "🐍"
}
emojify("I am so happy to eat pizza and code python", my_dict)

def print_shopping_list(recipe1, recipe2):
    set1 = set(recipe1)
    set2 = set(recipe2)
    combined_set = set1.union(set2)
    shopping_list = list(combined_set)
    print(shopping_list)
print_shopping_list(
    ["flour", "sugar", "eggs"],
    ["eggs", "butter", "sugar", "vanilla"]
)

def check_anagram(word1, word2):
    word1 = word1.lower().replace(" ", "")
    word2 = word2.lower().replace(" ", "")
    if sorted(word1) == sorted(word2):
        print("Yes, those are anagrams!")
    else:
        print("Nope, not an anagram.")
check_anagram("Clint Eastwood", "Old West Action")