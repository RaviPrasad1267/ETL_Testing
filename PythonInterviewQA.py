# Open brackets must be closed by the same type of brackets.
# Open brackets must be closed in the correct order.
# Every close bracket has a corresponding open bracket of the same type.
# ()[]{}
# ([])
# ([)]
# Method 1:
from logging import exception

# Q1 print the each vowels count in the given string

text = "ManjunathaM C"
vowels = "aeiouAEIOU"

vowel_count = {v: text.count(v) for v in vowels if v in text}
print(vowel_count)

# Method 2:
filterd = filter(lambda char: char in vowels, text)
for i in set(filterd):
    print(i , ":" , text.count(i))

# Method 3:
from collections import Counter
counter = Counter(text)
print(counter)
for k, v in counter.items():
    if k in vowels:
        print(k , ":" , v)

userstring = input("Please enter your string: ")
print("All characters frequency in the given string:", Counter(userstring))

# Reverse a string.


def reverse_string(s):
    reversed_string = s[::-1]
    print("Reversed string:", reversed_string)

reverse_string("Hello Madam")


# using for loop

def reverse_str_loop(s):
    rev_s = ""
    for i in s:
        rev_s = i + rev_s
    print(rev_s)


reverse_str_loop("Manjunatha M C")


# method 3 using join and reversed function

def reverse_rever_fun(s):
    rev_s = ''.join(reversed(s))
    print(rev_s)


reverse_rever_fun("Manjunatha M C")

# Method 4 using reduce fun
from functools import reduce


def rev_s_reduce(s):
    rev_s = reduce(lambda x, y: y + x, str)
    print(rev_s)


rev_s_reduce("Manjunatha M C")



# Check if a string is a palindrome.
def is_palindrome(s):
    if s == s[::-1]:
        print("Your string is palindrome")
    else:
        print(" Your string is not a palindrome")

is_palindrome("madam")

# Find the factorial of a number.

num = int(input("Enter a number to find factorial: "))
def factorial(num,result = 1):
    for i in range(1, num + 1):
        result = result * i
    print("Factorial of", num, "is", result)
factorial(num)

# Fibonacci series (using loop & recursion).
n = 10
def fibonacci_loop(n):
    a,b=0,1
    for i in range(n):
        print(a,end=" ")
        a,b = b,a+b

fibonacci_loop(7)

# Find the largest / smallest number in a list.
list1 = [34, 12, 5, 67, 23, 89, 2]
def find_largest_smallest(lst):
    big_num = max(lst)
    small_num = min(lst)
    print("Largest number is:",big_num,"Smallest number is:",small_num)
find_largest_smallest(list1)

# Count vowels in a string.
vowels = "aeiouAEIOU"

def vowelscount(s,count = 0):
    for i in s:
        if i in vowels:
            count =+ 1
    print("Total vowels count is:", count)

vowelscount("Hello Welcome to the python class")

# Print each vowels count in the given string.
def each_vowels_count(s):
    vowels_count = {i: s.count(i) for i in vowels if i in s}
    print("Each vowels count in the given string is:", vowels_count)
each_vowels_count("we are into the big world ")

# find the each vowels count using counter method
from collections import Counter
def each_vowels_count_counter(s):
    counter = Counter(s)
    for k,v in counter.items():
        if k in vowels:
            print(k, ":", v)
each_vowels_count_counter("I am learning python programming language")


# Check if a number is prime.

def chech_number_prime(num,count=0):
    for i in range(1,num+1):
        if num % i == 0:
            count += 1
    if count == 2:
        print(num, "is a prime number")
    else:
        print(num, "is not a prime number")

chech_number_prime(6)




# Swap two numbers without using a third variable.

m = 30
n = 50
def swap_numbers(a,b):
    print("Before swapping number is :",a,b)
    a,b = b,a
    print("After swapping number is :",a,b)

swap_numbers(m,n)




# Find duplicate elements in a list.

def dup_list_ele(list1):
    dup = []
    for i in list1:
        if list1.count(i)>1 and i not in dup:
            dup.append(i)
    print("Duplicate elements in the list are:",dup)

dup_list_ele([1,2,3,4,5,6,7,8,9,1,2])




# Sum of digits of a number.
def sum_of_digits(num,sum=0):
    for i in str(num):
        sum += int(i)
    print("Sum of digits of a number is :",sum)

sum_of_digits(12345)

# 🔹 Strings & Lists

# Remove duplicate characters from a string.
def remove_duplicate_char(s):
    final_res = ""
    for i in s:
        if i not in final_res:
            final_res += i
    print("Your string after removing duplicate characters is :",final_res)

remove_duplicate_char("Manjunatha M C")



# Sort a list without using sort().
def sort_list(lst):
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i] > lst[j]:
                lst[i], lst[j] = lst[j], lst[i]
    print("Sorted list is :",lst)

sort_list([10,100,30,400,1,3,7])

# using sort method
def list_sort_using_sort_method(lst):
    lst.sort()
    print("List ascending sort is :", lst)
    lst.sort(reverse=True)
    print("List descending sort id :", lst)

list_sort_using_sort_method([10,100,30,400,1,3,7])


# Find the second largest element in a list.

def second_largest_num(lst):
    unique_ele = set(lst)
    lst.sort(reverse=True)
    print(lst, "Second largest element from the list is :", lst[1])

second_largest_num([4000,4,7,200,47,5000])

# Count frequency of elements in a list.

def each_element_count(lst):
    each_ele_count = Counter(lst)
    print(lst , "Each element count in the list is :", each_ele_count)

each_element_count([10,40,68,20,10,2,2,2,4,4,5,68,68,68])

# Method 2 using dictionary
def dict_each_ele_count(lst):
    final_res = {i : lst.count(i) for i in lst}
    print(lst , "Each element count in the list is  using dict method:", final_res)

# Reverse words in a sentence.
def word_reverse(str):
    wordlist = str.split()
    reversed_words = ' '.join(reversed(wordlist))
    print(wordlist,"Reversed words in the sentence is :",reversed_words)

word_reverse("Hello welcome to the python programming class")

# Find common elements between two lists.
def common_elements(l1,l2):
    comm_ele = set (l1) & set (l2)
    print("Common elements between two lists are :",comm_ele)

common_elements([10,20,30,40,50],[30,40,50,60,70])


def only_l1_elements_elements(l1, l2):
    only_l1_ele = set(l1) - set(l2)
    print("Only l1 elements are :", only_l1_ele)

only_l1_elements_elements([10, 20, 30, 40, 50], [30, 40, 50, 60, 70])


def only_l2_elements_elements(l1, l2):
    only_l2_ele = set(l2) - set(l1)
    print("Only l2 elements are :", only_l2_ele)

only_l2_elements_elements([10, 20, 30, 40, 50], [30, 40, 50, 60, 70])

# set | operation
def unque_ele_from_both(l1,l2):
    unique_ele = set(l1) | set(l2)
    print("Unique elements from both lists are :", unique_ele)
unque_ele_from_both([10, 20, 30, 40, 50], [30, 40, 50, 60, 70])

# Remove all spaces from a string.
def remove_spaces(s):
    no_space_str = s.replace(" ", "")
    print("String after removing all spaces is :", no_space_str)
remove_spaces("Hello   welcome  to  python  programming")

# Convert a list of strings to uppercase.
def upper_str(str):
    upperstr=str.upper()
    print("String after converting to uppercase is :", upperstr)
upper_str("hello welcome to python programming")


# 🔹 Dictionaries & Sets

# Count occurrences of characters using a dictionary.
def char_count_dict(s):
    char_count = {i: s.count(i) for i in s}
    print("Character occurrences using dictionary is :", char_count)

# Merge two dictionaries.
def merge_dicts(d1,d2):
    merged_dict = {**d1, **d2}
    print("Merged dictionary is :", merged_dict)


# Find key with maximum value in a dictionary.
def key_with_max_value(d):
    max_key = max(d,key=d.get)
    print(d,"Key with maximum value in the dictionary is :", max_key, "with value :", d[max_key])
key_with_max_value({'a': 10, 'b': 25, 'c': 15})

def key_with_min_value(d):
    max_key = min(d,key=d.get)
    print(d,"Key with maximum value in the dictionary is :", max_key, "with value :", d[max_key])
key_with_min_value({'a': 10, 'b': 25, 'c': 15})

# Sort dictionary by values.
def sort_dict_by_key_values(d):
    sorted_key = dict(sorted(d.items(), key=lambda x: x[0]))  # by default ascending
    print("dict sorted by key is:", sorted_key)
    sorted_values = dict(sorted(d.items(), key=lambda x: x[1]))  # by default ascending
    print("dict sorted by values is:", sorted_values)

    desc_sor_key = dict(sorted(d.items(), key=lambda x: x[0], reverse=True))
    print("dict sorted by key in descending order is:", desc_sor_key)
    desc_sort_values = dict(sorted(d.items(), key=lambda x: x[1], reverse=True))
    print("dict sorted by values in descending order is:", desc_sort_values)


sort_dict_by_key_values({"a": 10, "b": 20, "c": 5, "d": 15})


# Remove duplicate values from a dictionary.
def remove_duplicates_values(d):
    seen = set()
    unique_dict = {}
    for k, v in d.items():
        if v not in seen:
            seen.add(v)
            unique_dict[k] = v
    print("Original dict: ", d , "Unique dict :",unique_dict)

remove_duplicates_values({'a': 10, 'b': 25, 'c': 10, 'd': 30})


# Find intersection of two sets.
def set_intersection(s1,s2):
    intersection = s1 & s2
    print("Intersection of two sets is :", intersection)

set_intersection({1,2,3,4,5},{4,5,6,7,8})



# Check if a key exists in a dictionary.
def check_key_in_dict(d,key):
    if key in d:
        print(f"Key '{key}' exists in the dictionary.")
    else:
        print(f"Key '{key}' does not exist in the dictionary.")

check_key_in_dict({'a':10,'b':1,'c':400},'a')

# Check value is present  in existing dictinary
def value_check_in_dict(d,value1):
    if value1 in d.values():
        print(f"Value {value1} is presnt in dict")
    else:
        print(f"Value {value1} not present in dict")

value_check_in_dict({'a':10,'b':1,'c':400},400)

""" Q1. Difference between / and //?
Answer:
/ → True division (returns float)
// → Floor division (returns integer or float)"""

# Example

a=5 / 2     # 2.5
b=5 // 2    # 2
c= -5 // 2   # -3  (important!)
print(a,b,c,sep="\n")

m=2
n=3
print("Value of m*n is:",m*n)
print("Value of m**n is:",m**n)

"""Q8. Difference between == and is?
== → value comparison
is → memory location comparison"""
# Example
e=[1,4]
d=[1,4]
print(e==d)
print(a is b)

"""Q11. Difference between and & or?
and → True if both True
or → True if any True
Q12. Output? (VERY COMMON INTERVIEW QUESTION)
print(10 and 20)
Answer: 20
📌 Logical operators return last evaluated value, not True/False."""

"""🔹 6. Identity Operators
is, is not
Q18. What does is check?
Memory address, not value.
a = None
print(a is None)   # True"""

# Simple if statment

Num = 13
if Num > 0:
    if Num % 2 == 0:
        print("Enterd value is Even Number")
    else:
        print("Enterd value is not Even Number")
else:
    print("Not entred a positive number")


# Simple if else ---two condition check
# Complex ot more if else we check more condition


a=10
b=20
c = input("Enter the option we want + or - or * or /:" )
if c == "+":
    print(a+b)
elif c =="-":
    print(a-b)
elif c== "*":
    print(a*b)
else:
    print(a/b)


age = int(input("Please enter your AGE: "))
status = "Adult" if age>18 else "Not a Adult"
print(status)
a=10
b=20

# swipe the two number without third vairble

print("Before swipe a and b value is :", a,b)

a,b = b, a
print("After swipe a and b value is :", a,b)

# String Functions
# 🔤 Case Conversion
"python".upper()                 # 'PYTHON'
"PYTHON".lower()                 # 'python'
"Python".capitalize()            # 'Python'
"hello world".title()            # 'Hello World'
"PyThOn".swapcase()              # 'pYtHoN'

# ✂️ Trimming
"  hi  ".strip()                 # 'hi'
"  hi".lstrip()                  # 'hi'
"hi  ".rstrip()                  # 'hi'
"unhappy".removeprefix("un")     # 'happy'
"file.txt".removesuffix(".txt")  # 'file'

# 🔍 Searching
"hello".find("e")                # 1
"hello".index("e")               # 1
"banana".count("a")              # 3
"python".startswith("py")        # True
"python".endswith("on")          # True

# ✅ Validation
"abc123".isalnum()               # True
"abc".isalpha()                  # True
"123".isdigit()                  # True
"hello".islower()                # True
"HELLO".isupper()                # True
"Hello World".istitle()          # True

# 🔁 Replace & Translate
"hello".replace("l", "x")

# 🔗 Split & Join
"a,b,c".split(",")               # ['a', 'b', 'c']
"-".join(["a", "b", "c"])        # 'a-b-c'

# 📐 Alignment & Formatting
"hi".center(6, "*")              # '**hi**'
"hi".ljust(5, "_")               # 'hi___'
"hi".rjust(5, "_")               # '___hi'
"42".zfill(5)                    # '00042'
"Hello {}".format("Sam")         # 'Hello Sam'

# 🔢 Partition
"email@test.com".partition("@")  # ('email', '@', 'test.com')


# ✅ Python String Slicing – Code-Based Interview Questions
#
# Write a program to reverse a string using slicing.
def reverse_str(s):
    reversed_str = s[::-1]
    print(str, "Reversed string is :", reversed_str)
reverse_str("Hello World")   # output dlroW olleH


# Write code to extract the first n characters from a string using slicing.

def first_n_char(s,n):
    first_n_str = s[:n]
    print(s,n, "First n characters from the string is :", first_n_str)
first_n_char("Hello Welcome to the python class",5)     # output is: Hello


# Write code to extract the last n characters from a string using slicing.
def last_n_char(s,n):
    last_n_char = s[-n:]
    print(s,n, "Last n characters from the string is :", last_n_char) # output is :lass

last_n_char("Hello Welcome to the python class",4)

# Write a program to remove the first and last character of a string using slicing.
def remove_first_last_char(s):
    final_output = s[1:-1]
    print(s, "String after removing first and last character is :", final_output) # output is :ello Welcome to the python clas

remove_first_last_char("Hello Welcome to the python class")

# Write code to print alternate characters of a string using slicing.
def alternate_char(s):
    alternative_char = s[::2]
    print(s," Alternate characters from the string is :", alternative_char) # HloWlcmto hyo as

alternate_char("Hello Welcome to the python class")


# Write a program to print alternate characters in reverse order using slicing.
def alternate_char_reverse(s):
    alternate_char_rev = s[::-2]
    print(s,"Alternate characters in reverse order is :", alternate_char_rev) #sal hto elWloH

alternate_char_reverse("Hello Welcome to the python class")

# Write code to extract a substring using negative indexing.
def substring_negative_index(s,start,end):
    substring_neg_index = s[start:end]
    print(s,"Substring using negative indexing is :", substring_neg_index) # output is :python
substring_negative_index("Hello Welcome to the python class",-13,-7)


# What will be the output of slicing s[2:7] for a given string? string is : "Hello Welcome to the python class"
# output is:llo W

# Write code to slice a string with a step value greater than 1.
def slice_with_step(s,step):
    sliced_str = s[::step]
    print(s,"String after slicing with step value greater than 1 is :", sliced_str) # HloWlcmto hyo as
slice_with_step("Hello Welcome to the python class",2)

# What will be the output when the start index is greater than the end index in slicing? output is :
# output is: empty string

# Write code using slicing with a negative step value.
def slice_negative_step(s):
    sliced_neg_step = s[::-1]
    print(s,"String after slicing with negative step value is :", sliced_neg_step) # ssalC nohtyP ot emocleW olleH
slice_negative_step("Hello Welcome to the python class")


# Write a program to create a copy of a string using slicing.
def copy_string(s):
    copied_str = s[:]
    print(s,"Copied string using slicing is :", copied_str) # Hello Welcome to the python class
copy_string("Hello Welcome to the python class")


# Write code to remove the first n characters from a string using slicing.
def remove_first_n_char(s,n):
    removed_first_n_char = s[n:]
    print(s,n,"String after removing first n characters is :", removed_first_n_char) # output is :llo Welcome to the python class

remove_first_n_char("Hello Welcome to the python class",2)


# Write code to remove the last n characters from a string using slicing.
def remove_last_n_char(s,n):
    removed_last_n_char = s[:-n]
    print(s,n,"String after removing last n characters is :", removed_last_n_char) # output is :Hello Welcome to the python

remove_last_n_char("Hello Welcome to the python class",5)


# What will be the output when slicing indices are out of range?
# output is : empty string or full string based on the indices used

# Write code combining multiple slicing operations on a string.
def multiple_slicing_operations(s):
    result = s[1:-1:2]
    print(s,"Result after combining multiple slicing operations is :", result) # el olmt hyo as

multiple_slicing_operations("Hello Welcome to the python class")


# Write code to demonstrate string immutability using slicing.
def string_immutability(s):
    try:
        s[0] = "h"
    except exception as e:
        print("Error:", e)
    modified_str = "h" + s[1:]
    print(s,"String after attempting to modify using slicing is :", modified_str) # hello Welcome to the python class

string_immutability("Hello Welcome to the python class")

# Write code to reverse a string using slicing and negative indexing.
def reverse_string_negative_index(s):
    reversed_str_neg_index = s[-1::-1]
    print(s,"Reversed string using slicing and negative indexing is :", reversed_str_neg_index) # ssalC nohtyP ot emocleW olleH
reverse_string_negative_index("Hello Welcome to the python class")

# LOOPS Concepts

"""🔹 1. What is a for loop in Python?

A for loop is used to iterate over a sequence:

list
tuple
string
set
dictionary
range
Python for loop works as a for-each loop, not index-based like C/Java."""

# Syntax
#for variable in iterable:
#    statement(s)

# 1. For loop in list
for i in [1,3,4,58,9]:
    print("elements from list:",i)

# Range syntax
# range(start, stop, step)  step by default is 1
# 📌 stop is exclusive
for i in range(1,6):
    print("elements from range with strat and stop ",i)
for i in range(6):
    print("elements from range with only stop",i)
for i in range(0,6,2):
    print("Elements from range with start,stopand step",i)
# for loop in string
s = "Welcome to the python class"
for i in s:
    print(i)

# write a program to find the no of vowel count aeiou
v="aeiou"
count=0
for i in s:
    if i in v:
        count += 1
print("vowels count from string is:",count)
# 2nd method
print("Vowels count is :",sum(1 for i in s.lower() if i in "aeiou"))

# program to find the even and odd number from the list
list1 = [1,4,6,7,8,2,3,4,67]
evenlist = [i for i in list1 if i%2==0]
oddlist =[i for i in list1 if i%2!=0]
print("Even numbes are:",evenlist)
print("Odd Numbers are:",oddlist)

# Method 2
even = []
odd = []
for i in list1:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print("Even numbes are:",even)
print("Odd Numbers are:",odd)

# Tuple in for loop
# Tuple in for loop
for i in (1,3,4,5,6):
    print("Tuple elements are:",i)

# for loop in set
# (Order not guaranteed)
for i in {1,4,6}:
    print("Set elements are:",i)

# for loop in dict elements
dict = {"Id":[1,2,3],"Name":["Manju","Praveen","Sanju"]}
# print the keys
for i in dict:  # Here we will get only keys not a key valyes
    print("Key value from dict:",i)

# print the values from the dict
for i in dict.values():  # Here we will get only values not a key
    print("Dict values are:",i)

# print both key and value from the dict
for key,value in dict.items(): # Here we will get both  keys and  values
    print("key and values are",key,value)

# Accessing the dict elements
data = {
    "Id": [1, 2, 3],
    "Name": ["Manju", "Praveen"],
    "City": ["BNG", "CHI"]
}

for i in d["ID"]:
    print("ID =",i ) # output is ID = 1, ID = 2, ID = 3

# Q1 output should be Id=1 Id=2 Id=3
# data["Id"] gives the list:[1, 2, 3]
# for i in data["Id"] loops through each value
# print(f"Id={i}") prints each value in the required format
for i in data["Id"]:
    print(f"Id={i}")

# Q2 OutPut is:
#Id = 1 Name= Manju City = BNG
#❓ Why is Id=3 missing when printing Name and City?
#Answer:
#Because zip() stops at the shortest iterable.
# if we observe our dict values Name and City have only have two valyes so zip function will stop at short values
for a,b,c in zip(data["Id"],data["Name"],data["City"]):
    print(f"Id={a},Name={b},City={c} ")

# ✅ 3. Convert dictionary into list of records (rows)
# output is : [{'Id': 1, 'Name': 'Manju', 'City': 'BNG'}, {'Id': 2, 'Name': 'Praveen', 'City': 'CHI'}]
records = []
for a,b,c in zip(data["Id"],data["Name"],data["City"]):
    records.append({"Id":a,"Name":b,"City":c})
print(records)


# ✅ 6. If interviewer asks: “How to handle unequal lengths?”
# Option 1: Use itertools.zip_longest
data1 = {
    "Id": [1, 2, 3,4],
    "Name": ["Manju", "Praveen"],
    "City": ["BNG", "CHI"]
}

from itertools import zip_longest
for a,b,c in zip_longest(data1["Id"],data1["Name"],data1["City"],fillvalue="Unknown"):  # By deafult fillvalue is None
    print(f"Id={a},Name={b},City={c}")


"""🔹 What is a while loop in Python?
A while loop is used to repeat a block of code as long as a condition is True.
It is condition-based, not sequence-based."""

#🔹 Syntax of while loop
# Value assign
#while condition:
#    statement(s)

# Example
i = 1
while i<5:
    print(i)
    i += 1   # If there is no update statment then it will run infinite loops

# print even numbers using the while loop
i = 2
while i<10:
    if i % 2==0:
        print("This is even number",i)
    else:
        print("This is odd Number:",i)
    i += 1


"""break → terminates the loop completely
continue → skips the current iteration and moves to the next one"""

# 1. break (Terminate the loop)
for i in range(1, 6):
    if i == 3:
        break  # stops the loop completely
    print(i)   # output is 1,2

# 2. continue (Skip current iteration)
for i in range(1, 6):
    if i == 3:
        continue  # skip this iteration
    print(i)  # Out put is 1,2,4,5 it will skip the 3rd

# ✅ Python for Loop – Most Asked Code-Based Interview Questions
#
# Write a program to print numbers from 1 to 10 using a for loop.
def print_numbers():
    for i in range(1,11):
        print(i)

print_numbers()

# second method  using while loop
def print_numbers_while():
    i=1
    while i<=10:
        print(i)
        i += 1
print_numbers_while()

# Write a program to print all even numbers between 1 and 100 using a for loop.
def print_even_numbers():
    for i in range(1,101):
        if i % 2==0:
            print(i)
print_even_numbers()

# Write a program to calculate the sum of first n natural numbers using a for loop.
def sum_of_n_natural_numbers(n):
    sum = 0
    for i in range(1,n+1):
        sum += i
    print("Sum of first", n, "natural numbers is:", sum)

sum_of_n_natural_numbers(10)


# Write a program to find the factorial of a number using a for loop.
def factorial_n(n,result=1):
    for i in range(1,n+1):
        result = result * i
    print("Factorial of", n, "is:", result)
factorial_n(5)


# Write a program to iterate over a string and print each character.
def string_print(str):
    for i in str:
        print(i)


string_print("Hello")


# Write a program to count the number of vowels in a string using a for loop.

def vowel_count(str, count=0):
    for i in str:
        if i in "aeiouAEIOU":
            count += 1


vowel_count("Hello AEiou iaeu")  # output is 10




# Write a program to iterate over a list and print each element with its index.
def print_listelemt_index(lst):
    for i in lst:
        print(f"Index of element {i} is :", lst.index(i))
# output is Index of element 10 is : 0 Index of element 20 is : 1 Index of element 30 is : 2 Index of element 10 is : 0 Index of element 40 is : 4

print_listelemt_index([10, 20, 30, 10, 40])



# Write a program to find the largest number in a list using a for loop.
def find_largest_num(lst):
    largest = lst[0]
    for i in lst:
        if i > largest:
            largest = i
    print("Largest number from the list is :", largest)

# Write a program to find the smallest number in a list using a for loop.
def smallest_lst(lst):
    smallest = lst[0]
    for i in lst:
        if i < smallest:
            smallest = i
    print("Smallest number from the list is :", smallest)

smallest_lst([10,20,5,3,67,2,89,1])


# Write a program to reverse a string using a for loop.
def reverse_string_loop(s):
    reversed_str = ""
    for i in s:
        reversed_str = i + reversed_str
    print("Reversed string is :", reversed_str)

reverse_string_loop("Hello World")     # output is dlroW olleH


# Write a program to check whether a string is a palindrome using a for loop.
def check_str_palidrome(s):
    reversed_str = ""
    for i in str:
        reversed_str = i + reversed_str
    if str == reversed_str:
        print("String is palindrome")
    else:
        print("String is not palindrome")

check_str_palidrome("madam")   # output is String is palindrome


# Write a program to print the multiplication table of a given number using a for loop.
def mul(n):
    for i in range(1, n + 1):
        print(n, "*", i, "=", n * i)


mul(10) # output is:



# Write a program to iterate over a dictionary and print keys and values using a for loop.
def dict_read(d):
    for k, v in d.items():
        print(f" key {k} : value {v}")


dict_read({'a': 1, 'b': 2, 'c': c})

# Write a program to count the frequency of characters in a string using a for loop.
def char_frequency(s):
    frequency = {}
    for i in s:
        if i in frequency:
            frequency[i] += 1
        else:
            frequency[i] = 1
    print("Character frequency is :", frequency)

char_frequency("hello world")  # output is {'h': 1, 'e': 1, 'l': 3, 'o': 2, ' ': 1, 'w': 1, 'r': 1, 'd': 1}



# Write a program to find common elements between two lists using a for loop.
def common_elements_lists(l1,l2):
    common_elements = []
    for i in l1:
        if i in l2:
            common_elements.append(i)
    print("Common elements between two lists are :", common_elements)

common_elements_lists([10,20,30,40],[30,40,50,60])  # output is [30, 40]

# Write a program to break a loop when a specific condition is met.
def break_loop_example():
    for i in range(1, 11):
        if i == 5:
            break
        print(i)
break_loop_example()



# Write a program to use continue in a for loop to skip certain values.
def continue_loop_example():
    for i in range(1, 11):
        if i % 2 == 0:
            continue
        print(i)
continue_loop_example()



# Write a program to iterate over a range with a step value using a for loop.
def range_with_step(step):
    for i in range(1, 21, step):
        print(i)
range_with_step(3)  # output is 1,4,7,10,13,16,19


# Write a program to demonstrate the use of else with a for loop.
def for_else_example():
    for i in range(1, 6):
        print(i)
    else:
        print("Loop completed successfully.")
for_else_example()


List

# A list is an ordered, mutable collection of items in Python
my_list = [1, 2, 3, 4, 5]  # Example list

| Function / Method | Syntax & Example            | Output                                |
| ----------------- | --------------------------- | ------------------------------------- |
| `append(item)`                | `my_list.append(6)`         | `[1, 2, 3, 4, 5, 6]`                  |
| `extend(list ot item of elemenst)`| `my_list.extend([7,8])`     | `[1,2,3,4,5,6,7,8]`                   |
| `insert(index,item)`          | `my_list.insert(2, 10)`     | `[1,2,10,3,4,5,...]`                  |
| `remove(item)`            | `my_list.remove(10)`        | `[1,2,3,4,...]`                       |
| `pop()`                   | `my_list.pop()`             | Removes last element: `[1,2,3,4,...]` |
| `index(iten)`             | `my_list.index(3)`          | `2`                                   |
| `count(iten)`             | `my_list.count(2)`          | `1`                                   |
| `sort()`                  | `my_list.sort()`            | `[1,2,3,4,...]` (ascending)           |
| `reverse()`               | `my_list.reverse()`         | `[...4,3,2,1]`                        |
| `copy()`                  | `new_list = my_list.copy()` | `[1,2,3,...]`                         |
| `clear()`                 | `my_list.clear()`           | `[]`                                  |


4. Difference between append() and extend()

Answer:

append() adds the entire object as a single element.

extend() adds each element of an iterable individually.

Example:

a = [1, 2]
b = [3, 4]

a.append(b)   # [1, 2, [3, 4]]
a.extend(b)   # [1, 2, 3, 4]  (if reset a first)

5. Difference between remove() and pop()

Answer:

remove(x) deletes the first occurrence of value x.

pop(i) deletes the element at index i and returns it.

Example:

my_list = [10, 20, 30, 20]

my_list.remove(20)  # [10, 30, 20]
my_list.pop(1)      # returns 30, list becomes [10, 20]

6. How to copy a list?

Answer:
There are several ways:

# Using copy() method
list1 = [1,2,3]
list2 = list1.copy()

# Using slicing
list3 = list1[:]

# Using list() constructor
list4 = list(list1)

7. How do you sort a list in descending order?

Answer:
Use sort(reverse=True) or sorted(list, reverse=True).

Example:

numbers = [4, 1, 7, 3]
numbers.sort(reverse=True)
print(numbers)  # [7, 4, 3, 1]

# Using sorted
new_list = sorted(numbers, reverse=True)

8. Can a list contain other lists?

Answer:
Yes, a list can contain nested lists, which allows you to create 2D or multidimensional lists.

Example:

matrix = [[1, 2], [3, 4], [5, 6]]
print(matrix[1][0])  # 3

9. How to iterate over a list?

Answer:

my_list = [1, 2, 3, 4]

# Using for loop
for item in my_list:
    print(item)

# Using while loop
i = 0
while i < len(my_list):
    print(my_list[i])
    i += 1

10. What is the difference between list.sort() and sorted()?

Answer:

list.sort() modifies the original list in place and returns None.

sorted(list) returns a new sorted list without changing the original.


1. What is a list in Python?

Answer:
A list is an ordered, mutable collection of elements in Python. It can contain elements of different data types (integers, strings, other lists, etc.). Lists are defined using square brackets [].

Example:

my_list = [1, 2, 3, "hello", [4, 5]]
print(my_list)


Output:

[1, 2, 3, 'hello', [4, 5]]

2. How do you access elements in a list?

Answer:
You can access elements using indexing or slicing.

Indexing: my_list[0] → first element

Negative indexing: my_list[-1] → last element

Slicing: my_list[1:4] → elements from index 1 to 3

Example:

my_list = [10, 20, 30, 40, 50]
print(my_list[2])    # 30
print(my_list[-1])   # 50
print(my_list[1:4])  # [20, 30, 40]


1. Reverse a list

Question: How do you reverse a list in Python?

Answer: There are multiple ways:

Method 1: Using reverse() (in-place)

my_list = [1, 2, 3, 4, 5]
my_list.reverse()
print(my_list)  # [5, 4, 3, 2, 1]


Method 2: Using slicing

my_list = [1, 2, 3, 4, 5]
reversed_list = my_list[::-1]
print(reversed_list)  # [5, 4, 3, 2, 1]


Method 3: Using reversed() (returns iterator)

my_list = [1, 2, 3, 4, 5]
reversed_list = list(reversed(my_list))
print(reversed_list)  # [5, 4, 3, 2, 1]

2. Get even numbers from a list

Question: How do you extract all even numbers from a list?

Answer: Using list comprehension:

my_list = [1, 2, 3, 4, 5, 6]
even_numbers = [x for x in my_list if x % 2 == 0]
print(even_numbers)  # [2, 4, 6]

3. Remove duplicates from a list

Question: How do you remove duplicates from a list?

Answer 1: Using set() (order may change)

my_list = [1, 2, 2, 3, 4, 4, 5]
unique_list = list(set(my_list))
print(unique_list)  # [1, 2, 3, 4, 5]  (order not guaranteed)


Answer 2: Preserve order

my_list = [1, 2, 2, 3, 4, 4, 5]
unique_list = []
for item in my_list:
    if item not in unique_list:
        unique_list.append(item)
print(unique_list)  # [1, 2, 3, 4, 5]

4. Get unique elements (elements appearing only once)

Question: How do you get elements that appear exactly once in a list?

Answer: Using list comprehension with count():

my_list = [1, 2, 2, 3, 4, 4, 5]
unique_elements = [x for x in my_list if my_list.count(x) == 1]
print(unique_elements)  # [1, 3, 5]

5. Get elements with a step (slicing)

Question: How do you get every nth element of a list?

Answer: Use slicing with a step:

my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# Every 2nd element
step_list = my_list[::2]
print(step_list)  # [0, 2, 4, 6, 8]

# Every 3rd element starting from index 1
step_list = my_list[1::3]
print(step_list)  # [1, 4, 7]

6. Check if a list is a palindrome

Question: How to check if a list reads the same forwards and backwards?

Answer:

my_list = [1, 2, 3, 2, 1]
if my_list == my_list[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

7. Common interview twist: Combine filters

Example: Get all even unique numbers in reverse order:

my_list = [1, 2, 2, 3, 4, 4, 5, 6]
even_unique = sorted(list(set([x for x in my_list if x % 2 == 0])), reverse=True)
print(even_unique)  # [6, 4, 2]


"""1️⃣ What is a List?
1. What is a List in Python?
A list is:
An ordered
Mutable (changeable)
Indexed
Can store duplicate values
Can hold multiple data types"""

my_list = [1, "apple", 3.5, True]
lst = [1, 2, 3]
lst1 = list((1, 2, 3)) # Using list() Constructor
# 3. Empty List
lst = []
lst = list()
# 4. From String
lst = list("python") #  output ['p', 'y', 't', 'h', 'o', 'n']
# 5. Using range()
lst = list(range(1, 6))  # output [1, 2, 3, 4, 5]
# 6. Nested List
lst = [[1, 2], [3, 4]]
# 4. List Slicing (VERY IMPORTANT)
# list_name[start : stop : step]
# start → inclusive
# stop → exclusive
# step → jump value

my_list = [1,3,5,6,"Manju","Hello",4,7,8]
# print frist and last element from the list
print(my_list[0:-1])
# print the last three elements from list
print(my_list[-3:])

# List Methods
# 1. append() ---->Adds element at the end
my_list.append(9)
# 2. extend() -------->Adds multiple elements
# 3. insert() ---->Adds element at specific index
# lst.insert(index, element)
# 4. remove() ----> Removes first occurrence of element
# lst.remove(element)
# 5. pop() ---->Removes element using index (default last)
# lst.pop()
# lst.pop(index)
# 6. clear() ---->Removes all elements
# lst.clear()
# 7. index() --->Returns index of element
# lst.index(element)
# lst.index(element, start, end)
# 8. count() ----->Returns number of occurrences
# 9. sort() --->Sorts list
# lst.sort()
# lst.sort(reverse=True)
# lst.sort(key=function)
# 10. reverse() ---->Reverses list
# 11. copy() --->Creates shallow copy
# new_list = lst.copy()
# Method 1


list1 = [1, 2, 3, 4, 5, 2, 3, 45, 12, 3, 4]
# OutPut : {1: 1, 2: 2, 3: 3, 4: 2, 5: 1, 45: 1, 12: 1}


# Method 2

from collections import Counter

list1 = [1, 2, 3, 4, 5, 2, 3, 45, 12, 3, 4]
result = dict(Counter(list1))

# method 4
finaloutput = {i: list1.count(i) for i in set(list1)}
print(finaloutput)


print(result)

# Method 3
result3 = {}
for i in set(list1):
    result3[i] = list1.count(i)
print(result3)




# 6. Difference: append() vs extend() (Interview Favorite)
lst1 = [1, 2]
lst1.append([3, 4])
# [1, 2, [3, 4]]

lst2 = [1, 2]
lst2.extend([3, 4])
# [1, 2, 3, 4]

"""List comprehension is a compact and readable way to create a new list 
by applying an expression to each item in an iterable, optionally with conditions."""
# It is faster and cleaner than using a traditional for loop.
# 1️⃣ Basic form : [expression for item in iterable]
numbers = [1, 2, 3, 4]
squares = [x * x for x in numbers]
print(squares)

# 🧱 With if condition (filtering) : [expression for item in iterable if condition]
numbers = [1, 2, 3, 4, 5, 6]
evens = [x for x in numbers if x % 2 == 0]
print(evens)

# 🧱 With if–else (conditional expression) :[expression_if_true if condition else expression_if_false for item in iterable]
numbers = [1, 2, 3, 4]
result = ["even" if x % 2 == 0 else "odd" for x in numbers]
print(result)  # ['odd', 'even', 'odd', 'even']

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Retrieve all even numbers
even_num = [num for row in matrix for num in row if num%2==0 ]
print(even_num)

# Flatten the matrix
flat_matrix = [num for row in matrix for num in row]
print(flat_matrix)

# ❓ Retrieve all elements greater than 2
data = [[1, 2], [3, 4, 5], [6]]

morethan_two = [num for row in data for num in row if num>2]
print(morethan_two)

# 🔹 3. Nested List with Strings
# ❓ Retrieve words with length > 3
words = [["apple", "bat"], ["cat", "dog"], ["elephant"]]
morethan_three = [word for row in words for word in row if len(word)>3]
print(morethan_three)

employees = [
    {"name": "A", "salary": 5000},
    {"name": "B", "salary": 7000},
    {"name": "C", "salary": 4000}
]

# ❓ Retrieve names with salary > 5000
Names = [emp["name"] for emp in employees if emp["salary"]>5000]
print(Names)


# Retrive the duplicate elements from the given list
list10 = [1, 2, 3, 1, 2, 3, 4, 5, 4, 5, 67, 8, 9]

# Method 1
from collections import Counter

list10 = [1, 2, 3, 1, 2, 3, 4, 5, 4, 5, 67, 8, 9]

# Count occurrences
count = Counter(list10)

# Keep only duplicates (count > 1)
duplicates = [item for item, freq in count.items() if freq > 1]

print(duplicates)


# method 2
list10 = [1, 2, 3, 1, 2, 3, 4, 5, 4, 5, 67, 8, 9]
seen = set()
duplicates = set()

for x in list10:
    if x in seen:
        duplicates.add(x)
    else:
        seen.add(x)

print(list(duplicates))

#method 3
lst = [1, 2, 2, 3]
duplicates = set([x for x in lst if lst.count(x) > 1])

# Q5: Find second largest element
lst = [10, 20, 4, 45, 99]
lst = list(set(lst))
lst.sort()
print(lst[-2])

# Interview question
list100 = [1,2,3,"Manju",4,"Hello"]  # output : [1,2,3,"ujnaM",4,"olleH"]
set100 = {1,2,3,"Manju",4,"Hello"}  # output : {1,2,3,"ujnaM",4,"olleH"}

finaloutput = []
for i in list100:
    if isinstance(i,str):
        finaloutput.append(i[::-1])
    else:
        finaloutput.append(i)
print("Final OutPut is using normal method:",finaloutput)

#Method 2 list compehensrion
finaloutput1 = [i[::-1] if isinstance(i,str) else i for i in list100]
print("Using the list Comphensrion :",finaloutput1)

setfinaloutput = set()
for i in set100:
    if isinstance(i,str):
        setfinaloutput.add(i[::-1])
    else:
        setfinaloutput.add(i)
print("Final OutPut is using normal method:",setfinaloutput)

#Method 2 list compehensrion
setfinaloutput1 = {i[::-1] if isinstance(i,str) else i for i in set100}
print("Using the list Comphensrion :",setfinaloutput1)


✅ 1. What is a Tuple in Python? (Definition)

A tuple is an ordered, immutable collection of elements in Python.

"""1️⃣ What is a Tuple?
A tuple is an immutable sequence type in Python.
Immutable means: once created, you cannot modify it (no append, remove, etc.).
Tuples can contain heterogeneous data: integers, strings, lists, other tuples, etc."""

# 2️⃣ Tuple Creation
t = (1, 2, 3)
t2 = 1, 2, 3   # parentheses are optional
t3 = ()        # empty tuple
t4 = (5,)      # single element tuple requires a comma
t5=((12,3),(4,5,7)) # Nested Tuple
# Complex Tuples
complex_tuple = (1, "hello", 3.14, (2, 3), [4, 5])

# Can contain nested tuples, lists, other objects.
# Immutable at top-level, but nested lists are mutable.

t = (1, (2, 3), (4, (5, 6)))
print(t[1])      # (2, 3)
print(t[1][0])   # 2
print(t[2][1][1])# 6
print(t[2][0]) # 4

t = (10, 20, 30, 40, 50)
print(t[1:4])     # (20, 30, 40)
print(t[:3])      # (10, 20, 30)
print(t[::2])     # (10, 30, 50)
print(t[::-1])    # (50, 40, 30, 20, 10)  # reverse

# ✅ Tip: Slicing returns a new tuple, original tuple remains unchanged.

"""Tuples have very few methods because they are immutable.
Method	Description
count(x)	Returns the number of times x appears
index(x[, start[, end]])	Returns the first index of x. Raises ValueError if not found"""

"""sequence.index(x[, start[, end]])
✔ sequence → list or tuple
✔ x → element to search
✔ start → optional starting index
✔ end → optional ending index (exclusive)"""

# ✔ Interview Tip: index() raises an exception if element is missing.

tup = (10, 20, 30, 20)
tup.index(20)        # 1
tup.index(20, 2)     # 3
tup.index(20, 2, 4)  # 3

lst = [1, 2, 3, 4, 2]

lst.index(2, -3)      # 4
lst.index(2, -4, -1)  # 1

# 7️⃣ Tuple Packing and Unpacking
# Packing
t = 1, 2, 3, 4
# Unpacking
a, b, c, d = t
print(a, b, c, d)  # 1 2 3 4

# Nested Unpacking
t = (1, (2, 3), 4)
a, (b, c), d = t
print(a, b, c, d)  # 1 2 3 4

# Example 2: Slicing Nested Tuples
matrix = ((1,2,3), (4,5,6), (7,8,9))
print(matrix[0:2])     # ((1,2,3),(4,5,6))
print(matrix[::2])     # ((1,2,3),(7,8,9))




🔹 Syntax:
my_tuple = (10, 20, 30)


You can also create a tuple without parentheses:

my_tuple = 10, 20, 30

✅ 2. Tuple Methods

Tuples have only 2 built-in methods (because they are immutable).

1️⃣ count()

Returns the number of times a value appears in the tuple.

t = (1, 2, 3, 2, 4, 2)
print(t.count(2))   # Output: 3

2️⃣ index()

Returns the index of the first occurrence of a value.

t = (10, 20, 30, 20)
print(t.index(20))   # Output: 1


You can also specify start and end:

print(t.index(20, 2))  # Output: 3

✅ 3. Nested Tuple

A tuple inside another tuple is called a Nested Tuple.

nested = (1, 2, (3, 4), (5, 6))

print(nested[2])       # (3, 4)
print(nested[2][1])    # 4


Here:

nested[2] gives (3, 4)

nested[2][1] gives 4

✅ 4. Tuple Unpacking

Tuple unpacking means assigning tuple values to variables in a single line.

t = (10, 20, 30)

a, b, c = t

print(a)  # 10
print(b)  # 20
print(c)  # 30

🔹 Using * for multiple values:
t = (1, 2, 3, 4, 5)

a, *b, c = t
print(a)  # 1
print(b)  # [2, 3, 4]
print(c)  # 5

✅ 5. Tuple Operations
1️⃣ Concatenation (+)

Combines two tuples.

t1 = (1, 2, 3)
t2 = (4, 5)

result = t1 + t2
print(result)   # (1, 2, 3, 4, 5)

2️⃣ Repetition (*)

Repeats tuple elements.

t = (1, 2)

print(t * 3)
# (1, 2, 1, 2, 1, 2)

3️⃣ Membership (in)

Checks if element exists in tuple.

t = (10, 20, 30)

print(20 in t)    # True
print(50 in t)    # False

✅ 6. Accessing Tuple Elements

You can access elements using:

🔹 1. Indexing
t = (10, 20, 30, 40)

print(t[0])   # 10
print(t[-1])  # 40

🔹 2. Slicing
t = (10, 20, 30, 40, 50)

print(t[1:4])   # (20, 30, 40)
print(t[:3])    # (10, 20, 30)
print(t[::2])   # (10, 30, 50)

t = ((2, 5), (1, 2), (5, 8))
✅ Sort by First Element
✔ Method 1: Using sorted() with key
t = ((2, 5), (1, 2), (5, 8))

sorted_t = tuple(sorted(t, key=lambda x: x[0]))

print(sorted_t)
✅ Output:
((1, 2), (2, 5), (5, 8))
🔎 Explanation
sorted() → sorts elements

key=lambda x: x[0] → sort using first element

x[0] → first value of each inner tuple

Convert back to tuple using tuple()

✅ Sort by Second Element
sorted_t = tuple(sorted(t, key=lambda x: x[1]))
print(sorted_t)
✅ Sort in Descending Order
sorted_t = tuple(sorted(t, key=lambda x: x[0], reverse=True))
print(sorted_t)
🔥 Important Interview Variations
⭐ Q1: Sort by First Element, If Tie Then Second
t = ((2, 5), (1, 7), (2, 3))

sorted_t = tuple(sorted(t))
print(sorted_t)
✅ Output:
((1, 7), (2, 3), (2, 5))
👉 Python automatically sorts:

First by index 0

If equal → then by index 1

⭐ Q2: Why can't we use .sort() directly?
Because:

Tuples are immutable

They don’t have a .sort() method

✅ Important Interview Points
Feature	Tuple	List
Mutable	❌ No	✅ Yes
Methods	2	Many
Performance	Faster	Slower
Use case	Fixed data	Dynamic data

"""1. Python Set – Definition
1. Python Set – Definition
A set in Python is:
An unordered collection of unique elements
Mutable (you can add/remove elements)
Does not allow duplicates
Elements must be immutable (hashable)"""

# Set creation
s = {1, 2, 3}
s = set([1, 2, 3])
s = set()     # correct
s = {}        # ❌ creates dictionary
s = {"Manjunatha M C"}
print(s)
s1 = set("banana") # {'Manjunatha M C'}
print(s1)   #  {'b', 'n', 'a'}

"""4. Complex Set Explained
Allowed Elements

✔ int
✔ float
✔ str
✔ tuple
✔ frozenset

Not Allowed

❌ list
❌ set
❌ dict"""

s = {1, (2, 3), "python"}

# 5. Accessing Elements from Set
# ❌ Indexing NOT allowed
# s[0]   # TypeError

set1 = {1,3,6,"Manju","Hello",6,7}
# 1️⃣ add() ---->Adds single element
set1.add(5000)
# 2️⃣ update()-----> Adds multiple elements
set1.update([10,20])
# 3️⃣ remove() --------->Removes element (ERROR if not found)
set1.remove(1)
# 4️⃣ discard() ------->Removes element (NO error)
set1.discard(1)
# 5️⃣ pop() ----->Removes random element
set1.pop()
# 6️⃣ clear() ------->Removes all elements
# shallow copy
set2 = set1.copy()


# Set Operations
# 1.union  = |
# 2. intersection = &
# 3. difference  = -
# 4.Symmetric difference = ^
set_1 = {1,2,3,4}
set_2 = {3,4,7,9}
print("After union is:",set_1.union(set_2))  # Combines sets selmets remove the duplicates elements
print("After union is:",set_1 | (set_2))

print("After Intersection is:",set_1.intersection(set_2))  # Common elements elements
print("After Intersection is:",set_1 & (set_2))

print("After difference is:",set_1.difference(set_2))  # Elements in s1 not in s2
print("After difference is:",set_1 - (set_2))

print("After symmetricdiff is:",set_1.symmetric_difference(set_2))  # Not comman elements
print("After symmetricdiff is:",set_1 ^ (set_2))

# 1️⃣2️⃣ intersection_update() ----->Updates original set
set_1.intersection_update(set_2)
print("intersection_update:",set_1)

"""1️⃣ What is a Frozen Set?
A frozen set in Python is like a regular set, but immutable:
You cannot add or remove elements once it’s created.
It cannot be changed, which makes it hashable.
Being hashable means it can be used as a key in a dictionary or an element of another set.
Regular sets cannot do this because they are mutable."""

# 2️⃣ Creating a Frozen Set
# Create a frozen set
fs = frozenset([1, 2, 3, 4])

print(fs)         # Output: frozenset({1, 2, 3, 4})
print(type(fs))   # Output: <class 'frozenset'>

✅ 1. Set Definition in Python

A set is an unordered, mutable collection of unique elements.

✅ 2. Set Methods

Here are the most important set methods:

1️⃣ add()

Adds one element.

s = {1, 2, 3}
s.add(4)
print(s)   # {1, 2, 3, 4}

2️⃣ update()

Adds multiple elements (list, tuple, set).

s = {1, 2}
s.update([3, 4])
print(s)   # {1, 2, 3, 4}

3️⃣ remove()

Removes element. Gives error if element not found.

s = {1, 2, 3}
s.remove(2)

4️⃣ discard()

Removes element. No error if element not found.

s = {1, 2, 3}
s.discard(5)   # No error

5️⃣ pop()

Removes and returns a random element.

s = {10, 20, 30}
print(s.pop())

6️⃣ clear()

Removes all elements.

s.clear()

7️⃣ copy()

Returns shallow copy.

new_set = s.copy()

✅ 3. Set Operations (Very Important for Interviews)

Let:

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

1️⃣ Union ( | )

All elements from both sets.

print(A | B)
# {1, 2, 3, 4, 5, 6}


OR

print(A.union(B))

2️⃣ Intersection ( & )

Common elements.

print(A & B)
# {3, 4}


OR

print(A.intersection(B))

3️⃣ Difference ( - )

Elements in A but not in B.

print(A - B)
# {1, 2}

4️⃣ Symmetric Difference ( ^ )

Elements in A or B but not both.

print(A ^ B)
# {1, 2, 5, 6}

5️⃣ Subset & Superset
A = {1, 2}
B = {1, 2, 3, 4}

print(A.issubset(B))    # True
print(B.issuperset(A))  # True

✅ 4. Most Asked Interview Questions on Set
⭐ Q1: How do you remove duplicates from a list?
lst = [1, 2, 2, 3, 4, 4]
unique = list(set(lst))
print(unique)

⭐ Q2: Difference between remove() and discard()?
remove()	discard()
Error if element not found	No error
Used when sure element exists	Safer
⭐ Q3: Why are sets faster than lists?

Because sets use hashing, so:

Membership check in → O(1)

List membership → O(n)

⭐ Q4: Can a set contain a list?

❌ No — because list is mutable.

s = {[1,2]}  # Error


✅ But tuple is allowed:

s = {(1,2)}

⭐ Q5: What is Frozen Set?

A frozenset is an immutable version of set.

fs = frozenset([1,2,3])


Cannot add or remove elements

Can be used as dictionary key

⭐ Q6: Find common elements between two lists.
a = [1,2,3,4]
b = [3,4,5,6]

common = list(set(a) & set(b))
print(common)  # [3,4]

⭐ Q7: Find unique elements from two lists.
unique = list(set(a) ^ set(b))


4.Dict:
🟦 What is a Dictionary in Python?

A dictionary is a mutable, unordered collection of key–value pairs.

📌 Key points:

1.Keys must be unique
2.Keys must be immutable (string, number, tuple…)
3.Values can be anything (list, dict, set, etc.)
4.Items are stored as {key: value}

1.1 Accessing Values  d[Keyname] or d.get(KeyValue)
1.2 Adding / Updating  d[NewKey]=Value or d.update({"NewKey": 30})
1.3 Removing Items   # pop(),popitem() del d[] and clear
1.4 How we can iterate Dict


"""1. Python Dictionary – Definition
A dictionary (dict) is:
A collection of key : value pairs
Unordered (insertion-ordered from Python 3.7+)
Mutable
Keys must be unique and immutable
Values can be of any data type"""

# Dict Creation
d = {"a": 1, "b": 2}
d = dict(a=1, b=2)
d = dict([("a", 1), ("b", 2)])
keys = ["a", "b"]
values = [1, 2]
d = dict(zip(keys, values))
d = {}
d = dict()

# 4. Complex Dictionary (Nested Dictionary)
student = {
    "name": "Manju",
    "marks": {"math": 90, "science": 85},
    "skills": ["Python", "SQL"]
}

print(student["marks"]["math"]) # 90

# 5. Accessing Dictionary Elements
# Using get method and d["key"]
# 1️⃣ Using Key  ❌ Raises KeyError if key not found
print(student["skills"])  # ["Python", "SQL"]
print(student.get('skills'))  # ["Python", "SQL"]

# 2️⃣ Using get() (Recommended)
print(student.get("marks"))
print(student.get("Id","Key Not Found"))

# Accessing the dict elements using the loop
for i in student:
    print(i)  # We only get the key

for i in student.values():
    print(i)  # We can print only values

for i,j in student.items():
    print(i,j)   # we can access both key and valyes


# Q5: How to reverse a dictionary?
# rev = {v: k for k, v in student.items()}

# 6. Dictionary Methods (ALL with Syntax & Sample Output)
# 1️⃣ get()
print(student.get("marks","Key Not Found"))
# 2️⃣ keys()
print(student.keys())
# 3️⃣ values()
print(student.values())
# 4️⃣ items()
print(student.items())
# 5️⃣ update()
student.update({"Sid":[1,2,4]})
# 6️⃣ pop()
student.pop("name")
# 7️⃣ popitem() --->Removes last inserted item

✅ Q1: How to access dictionary values?
d = {"name": "Alice", "age": 30}

print(d["name"])        # Alice
print(d.get("age"))     # 30

🔹 Difference:

d["key"] → Error if key not found

d.get("key") → Returns None (or default value)

print(d.get("salary", 0))   # 0

✅ Q2: How to add or update values?
d = {"a": 1, "b": 2}

# Add
d["c"] = 3

# Update
d["a"] = 10

print(d)

✅ Q3: How to remove elements?
d = {"a": 1, "b": 2, "c": 3}

d.pop("b")        # Removes key 'b'
d.popitem()       # Removes last inserted item
del d["a"]        # Deletes key
d.clear()         # Removes all items

✅ Q4: Important Dictionary Methods
Method	Description
keys()	Returns all keys
values()	Returns all values
items()	Returns key-value pairs
update()	Updates dictionary
pop()	Removes specific key
popitem()	Removes last inserted item
get()	Returns value safely
setdefault()	Returns value, adds key if not present

Example:

d = {"x": 10, "y": 20}
print(d.keys())
print(d.values())
print(d.items())

✅ Q5: Difference between pop() and popitem()?
pop()	popitem()
Removes specific key	Removes last inserted key
Requires argument	No argument needed
✅ Q6: How to check if key exists?
d = {"a": 1, "b": 2}

print("a" in d)   # True

✅ Q7: Iterate through dictionary
d = {"a": 1, "b": 2, "c": 3}

# Keys
for key in d:
    print(key)

# Values
for value in d.values():
    print(value)

# Key-Value pairs
for k, v in d.items():
    print(k, v)

✅ Q8: Dictionary Comprehension (Very Important)
squares = {x: x*x for x in range(1, 6)}
print(squares)
# {1:1, 2:4, 3:9, 4:16, 5:25}

✅ Q9: How to merge two dictionaries?
d1 = {"a": 1}
d2 = {"b": 2}

# Method 1
merged = {**d1, **d2}

# Method 2
d1.update(d2)

✅ Q10: How to sort a dictionary?
🔹 Sort by key
d = {"b": 2, "a": 1, "c": 3}
sorted_dict = dict(sorted(d.items()))

🔹 Sort by value
sorted_dict = dict(sorted(d.items(), key=lambda x: x[1]))

✅ Q11: Can dictionary keys be mutable?

❌ No

d = {[1,2]: "value"}   # Error


✅ Allowed:

d = {(1,2): "value"}


Keys must be immutable.

✅ Q12: What is Nested Dictionary?

Dictionary inside another dictionary.

student = {
    "name": "John",
    "marks": {
        "math": 90,
        "science": 85
    }
}

print(student["marks"]["math"])   # 90

✅ Q13: Count frequency of elements using dictionary
lst = [1,2,2,3,3,3]

freq = {}
for item in lst:
    freq[item] = freq.get(item, 0) + 1

print(freq)
# {1:1, 2:2, 3:3}

✅ Q14: Difference Between dict and OrderedDict?

Python 3.7+ → Normal dictionary maintains insertion order

Earlier versions → Use OrderedDict

✅ Q15: Time Complexity of Dictionary Operations
Operation	Complexity
Access	O(1)
Insert	O(1)
Delete	O(1)
Search	O(1)

(Because dictionary uses hashing)

🔥 Advanced Interview Questions
⭐ Find the key with maximum value
d = {"a": 10, "b": 50, "c": 30}

max_key = max(d, key=d.get)
print(max_key)   # b

⭐ Reverse a dictionary (swap keys & values)
d = {"a": 1, "b": 2}

reversed_dict = {v: k for k, v in d.items()}
print(reversed_dict)

⭐ Remove duplicate values from dictionary
d = {"a": 1, "b": 2, "c": 1}

unique = {}
for k, v in d.items():
    if v not in unique.values():
        unique[k] = v

print(unique)

🎯 Real Interview Concept Questions

Why are dictionary operations fast?
→ Because they use hashing.


(d.month - 1) // 3 + 1




1️⃣ time Class (datetime.time)

Represents time only (hours, minutes, seconds, microseconds).

Syntax:

time(hour=0, minute=0, second=0, microsecond=0, tzinfo=None)

Option	Description	Example	Output
hour	Hour (0-23)	time(14)	14:00:00
minute	Minute (0-59)	time(14,30)	14:30:00
second	Second (0-59)	time(14,30,45)	14:30:45
microsecond	Microsecond (0-999999)	time(14,30,45,123456)	14:30:45.123456
tzinfo	Timezone info	time(14,30,tzinfo=None)	14:30:00

Example:

from datetime import time
t = time(14, 30, 45)
print(t)  # 14:30:45

2️⃣ date Class (datetime.date)

Represents date only (year, month, day).

Syntax:

date(year, month, day)

Option	Description	Example	Output
year	Year	date(2026,2,16)	2026-02-16
month	Month	date(2026,2,16)	2026-02-16
day	Day	date(2026,2,16)	2026-02-16
.today()	Current date	date.today()	2026-02-16
.weekday()	0=Monday	date.today().weekday()	0
.isoweekday()	1=Monday	date.today().isoweekday()	1
.replace(year=)	Change year/month/day	date.today().replace(year=2030)	2030-02-16

Example:

from datetime import date
d = date(2026, 2, 16)
print(d.year, d.month, d.day)  # 2026 2 16

3️⃣ timedelta Class (datetime.timedelta)

Represents difference between dates or times.

Syntax:

timedelta(days=0, seconds=0, microseconds=0, milliseconds=0, minutes=0, hours=0, weeks=0)

Option	Description	Example	Output
days	Add/subtract days	timedelta(days=5)	5 days, 0:00:00
seconds	Add/subtract seconds	timedelta(seconds=60)	0:01:00
microseconds	Microseconds	timedelta(microseconds=1000)	0:00:00.001000
milliseconds	Milliseconds	timedelta(milliseconds=2000)	0:00:02
minutes	Minutes	timedelta(minutes=30)	0:30:00
hours	Hours	timedelta(hours=2)	2:00:00
weeks	Weeks	timedelta(weeks=1)	7 days, 0:00:00

Example:

from datetime import date, timedelta
d = date(2026,2,16)
print(d + timedelta(days=10))  # 2026-02-26

4️⃣ relativedelta (from dateutil)

Represents relative difference between dates and can handle months & years (unlike timedelta).

Syntax:

from dateutil.relativedelta import relativedelta
relativedelta(years=0, months=0, days=0, hours=0, minutes=0, seconds=0, weekday=None)

Option	Description	Example	Output
years	Add/Subtract years	relativedelta(years=2)	+2 years
months	Add/Subtract months	relativedelta(months=3)	+3 months
days	Add/Subtract days	relativedelta(days=10)	+10 days
hours	Hours	relativedelta(hours=2)	+2 hours
minutes	Minutes	relativedelta(minutes=30)	+30 minutes
seconds	Seconds	relativedelta(seconds=45)	+45 seconds
weekday	Set nearest weekday	relativedelta(weekday=2)	Next Tuesday

Example:

from datetime import date
from dateutil.relativedelta import relativedelta

d = date(2026,2,16)
print(d + relativedelta(months=3, years=1))  # 2027-05-16

✅ Summary / Quick Interview Notes

Get Year/Month/Day → date.today().year/month/day

Add/Subtract Days → timedelta(days=…)

Add/Subtract Months/Years → relativedelta(months=…, years=…)

Time only → time(hour, minute, second)

timedelta → days, seconds, minutes, hours, weeks

relativedelta → months & years + all timedelta options

Date:

| Option            | Description           | Example                           | Output     |
| ----------------- | --------------------- | --------------------------------- | ---------- |
| `year`            | Year                  | `date(2026,2,16)`                 | 2026-02-16 |
| `month`           | Month                 | `date(2026,2,16)`                 | 2026-02-16 |
| `day`             | Day                   | `date(2026,2,16)`                 | 2026-02-16 |
| `.today()`        | Current date          | `date.today()`                    | 2026-02-16 |
| `.weekday()`      | 0=Monday              | `date.today().weekday()`          | 0          |
| `.isoweekday()`   | 1=Monday              | `date.today().isoweekday()`       | 1          |
| `.replace(year=)` | Change year/month/day | `date.today().replace(year=2030)` | 2030-02-16 |



Timedelta:
| Option         | Description          | Example                        | Output          |
| -------------- | -------------------- | ------------------------------ | --------------- |
| `days`         | Add/subtract days    | `timedelta(days=5)`            | 5 days, 0:00:00 |
| `seconds`      | Add/subtract seconds | `timedelta(seconds=60)`        | 0:01:00         |
| `microseconds` | Microseconds         | `timedelta(microseconds=1000)` | 0:00:00.001000  |
| `milliseconds` | Milliseconds         | `timedelta(milliseconds=2000)` | 0:00:02         |
| `minutes`      | Minutes              | `timedelta(minutes=30)`        | 0:30:00         |
| `hours`        | Hours                | `timedelta(hours=2)`           | 2:00:00         |
| `weeks`        | Weeks                | `timedelta(weeks=1)`           | 7 days, 0:00:00 |


datetime:
| Option        | Description   | Example                                 | Output                     |
| ------------- | ------------- | --------------------------------------- | -------------------------- |
| `year`        | Year          | `datetime(2026,2,16)`                   | 2026-02-16 00:00:00        |
| `month`       | Month         | `datetime(2026,2,16)`                   | 2026-02-16 00:00:00        |
| `day`         | Day           | `datetime(2026,2,16)`                   | 2026-02-16 00:00:00        |
| `hour`        | Hour          | `datetime(2026,2,16,14)`                | 2026-02-16 14:00:00        |
| `minute`      | Minute        | `datetime(2026,2,16,14,30)`             | 2026-02-16 14:30:00        |
| `second`      | Second        | `datetime(2026,2,16,14,30,45)`          | 2026-02-16 14:30:45        |
| `microsecond` | Microsecond   | `datetime(2026,2,16,14,30,45,123456)`   | 2026-02-16 14:30:45.123456 |
| `tzinfo`      | Timezone info | `datetime(2026,2,16,14,30,tzinfo=None)` | 2026-02-16 14:30:00        |


from datetime import datetime
from dateutil.relativedelta import relativedelta

dt1 = datetime(2026,2,16,14,30,45)
dt2 = datetime(2000,5,10,10,15,30)

diff = relativedelta(dt1, dt2)

print(f"Years:{diff.years}, Months:{diff.months}, Days:{diff.days}, Hours:{diff.hours}, Minutes:{diff.minutes}, Seconds:{diff.seconds}")




relativedelta:

| Option    | Description         | Example                     | Output       |
| --------- | ------------------- | --------------------------- | ------------ |
| `years`   | Add/Subtract years  | `relativedelta(years=2)`    | +2 years     |
| `months`  | Add/Subtract months | `relativedelta(months=3)`   | +3 months    |
| `days`    | Add/Subtract days   | `relativedelta(days=10)`    | +10 days     |
| `hours`   | Hours               | `relativedelta(hours=2)`    | +2 hours     |
| `minutes` | Minutes             | `relativedelta(minutes=30)` | +30 minutes  |
| `seconds` | Seconds             | `relativedelta(seconds=45)` | +45 seconds  |
| `weekday` | Set nearest weekday | `relativedelta(weekday=2)`  | Next Tuesday |



✅ Definition

A function is a block of reusable code.
You define a function using the def keyword.


1. Defining and Calling Functions (def)
2. Arguments and Return Values
3. Default Arguments
4. Keyword Arguments
5. *args (Variable-Length Positional Arguments)
6. **kwargs (Variable-Length Keyword Arguments)
7. Using *args and **kwargs Together


# 1. Defining and Calling Functions (def)
# 2. Arguments and Return Values
# 3. Default Arguments
# 4. Keyword Arguments
# 5. *args (Variable-Length Positional Arguments)
# 6. **kwargs (Variable-Length Keyword Arguments)
# 7. Using *args and **kwargs Together


# 1. Defining and Calling Functions (def)


def add():
    a=2
    b=4
    c=a+b
    print("add fun Two number sum is:",c)

add()   # Fun calling


# 2. Arguments and Return Values

def add1(a,b):      # Parameters
    c=a+b
    return  c

v1=add1(100,58)    # Arguments
print("Value 1 is:",v1)
v2=add1(5000,6000000)
print("Value 2 is:",v2)
v3=add1(50,20)
print("Value 3 is:",v3)

# 3. Default Arguments
def defun(name="Suresh"):
    print("My name is:",name)

defun()
defun("Ravi")


# 4. Keyword Arguments

def keywordfun(name,age):
    print(f"My name is {name} and my age is:{age}")

keywordfun(name="Suresh",age=28)
keywordfun(age=87,name="jordan")




# 5. *args (Variable-Length Positional Arguments)

def VLPAfun(*args):
    print("My args values are:",args)
    print(args[1])

VLPAfun(1,2,4)
VLPAfun(1,30)
#VLPAfun(1)
VLPAfun(1,4,5,6,7,8,9,10000)

# 6. **kwargs (Variable-Length Keyword Arguments)
def kwargsfun(**kwargs):
    print(kwargs)


kwargsfun(name="Suresh",age=32)
kwargsfun(name="jordan",age=56,Location="UK")
kwargsfun(name="Ravi Kiran",age=22,Location="HYD",sal=500000)

# 7. Using *args and **kwargs Together

def argskwargs(a,b,*args,**kwargs):
    print('Value of a and b is:',a,b)
    print('Values of args is:',args)
    print('Values of kwargs is:',kwargs)

argskwargs(8,10,50000,40000,x="Suresh",y="Hello",Age=29)



Error Handling
------------------------------
1. Error Handling (Exception Handling)
Error handling in Python allows you to respond to errors (also called exceptions) gracefully without crashing the program.
When Python encounters an error during program execution, it “throws” an exception. You can “handle” these
exceptions using try, except, finally, and else.

2. Try–Except Blocks
try:
    # Code that may cause an error
except ExceptionType:
    # Code that runs if the error occurs


3. Multiple Exception Handling

Syntax 1: Multiple except blocks
try:
    # risky code
except ValueError:
    # handle ValueError
except TypeError:
    # handle TypeError

Syntax 2: Multiple exceptions in one block
try:
    # risky code
except (ValueError, TypeError):
    # handle both

4. Finally Block
The finally block runs whether or not an exception occurs, often used
for cleanup (closing files, releasing resources, etc.)

Syntax:
try:
    # risky code
except SomeError:
    # handle error
finally:
    # code that always runs

5. Common Exceptions
(a) ValueError:Occurs when a function receives an argument of correct type but invalid value.
(b) TypeError: Occurs when an operation is applied to an object of inappropriate type.
(c) ZeroDivisionError: Occurs when dividing a number by zero.
(d) IndexError : Occurs when accessing an invalid list index.
(e) KeyError : Occurs when accessing a non-existing dictionary key.
(f) FileNotFoundError : Occurs when attempting to open a non-existent file.


File Operations :

1. Opening a File

Use the built-in open() function.

file = open("example.txt", "r")  # Open for reading
file.close()

Common Modes
Mode	Description
"r"	Read (default)
"w"	Write (overwrites file)
"a"	Append
"x"	Create (fails if exists)
"b"	Binary mode
"t"	Text mode (default)
"+"	Read & write

Examples:

open("file.txt", "w")     # Write mode
open("file.txt", "a")     # Append mode
open("file.txt", "rb")    # Read binary
open("file.txt", "r+")    # Read & write

2. Closing a File
file = open("example.txt", "r")
file.close()

Best Practice (Recommended)

Use with statement (auto closes file):

with open("example.txt", "r") as file:
    content = file.read()

3. Reading from a File
a) Read entire file
with open("example.txt", "r") as file:
    content = file.read()
    print(content)

b) Read one line
with open("example.txt", "r") as file:
    line = file.readline()
    print(line)

c) Read all lines into list
with open("example.txt", "r") as file:
    lines = file.readlines()
    print(lines)

d) Read line-by-line (efficient)
with open("example.txt", "r") as file:
    for line in file:
        print(line.strip())

4. Writing to a File
a) Write (overwrites file)
with open("example.txt", "w") as file:
    file.write("Hello World\n")

b) Write multiple lines
lines = ["Line 1\n", "Line 2\n", "Line 3\n"]

with open("example.txt", "w") as file:
    file.writelines(lines)

5. Appending to a File
with open("example.txt", "a") as file:
    file.write("New line added\n")

6. Creating a File
with open("newfile.txt", "x") as file:
    file.write("File created")

7. File Pointer Operations
a) Get current position
with open("example.txt", "r") as file:
    print(file.tell())

b) Move file pointer
with open("example.txt", "r") as file:
    file.seek(5)
    print(file.read())

8. Checking if File Exists
import os

if os.path.exists("example.txt"):
    print("File exists")

9. Deleting a File
import os
os.remove("example.txt")

10. Renaming a File
import os
os.rename("old.txt", "new.txt")

11. Working with Binary Files
with open("image.jpg", "rb") as file:
    data = file.read()


Writing binary:

with open("copy.jpg", "wb") as file:
    file.write(data)

file = open("data.csv", "r")
content = file.read()
print(content)
file.close()
Python
does
not care
about
the
extension — it
just
reads
bytes or text.

❗ 2.
But
Structure
Handling is Different
Even
though
you
can
use
basic
file
methods, some
file
types
need
special
libraries
to
properly
handle
their
structure.

CSV
Files
You
can
use
open()
directly, but
better
to
use
the
built - in csv
module.

Example(recommended
way):

import csv

with open("data.csv", "r") as file:
    reader = csv.reader(file)
for row in reader:
    print(row)
Why? Because
CSV
has
comma - separated
structure.

JSON
Files
You
can
read
with open(), but should use the json module.

Example:

    import json

with open("data.json", "r") as file:
    data = json.load(file)
print(data)
Why? Because
JSON
needs
parsing
into
dictionary / list.

Excel
Files(.xlsx)
⚠ You
cannot
properly
read
Excel
files
using
only
open().

Excel
files
are
binary
structured
files.You
need
libraries
like:

openpyxl

pandas

xlrd

Example:

import pandas as pd

df = pd.read_excel("data.xlsx")
print(df)


✅ 1. Basic File Operations (open, read, write, close, etc.)

These work for all file types because Python treats them as plain files.

Examples:

.txt

.csv

.json

.xlsx

.pdf

.jpg

Example:

file = open("data.csv", "r")
content = file.read()
print(content)
file.close()


Python does not care about the extension — it just reads bytes or text.

❗ 2. But Structure Handling is Different

Even though you can use basic file methods, some file types need special libraries to properly handle their structure.

CSV Files

You can use open() directly, but better to use the built-in csv module.

Example (recommended way):

import csv

with open("data.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)


Why? Because CSV has comma-separated structure.

JSON Files

You can read with open(), but should use the json module.

Example:

import json

with open("data.json", "r") as file:
    data = json.load(file)
    print(data)


Why? Because JSON needs parsing into dictionary/list.

Excel Files (.xlsx)

⚠ You cannot properly read Excel files using only open().

Excel files are binary structured files. You need libraries like:

openpyxl

pandas

xlrd

Example:

import pandas as pd

df = pd.read_excel("data.xlsx")
print(df)

🔥 Summary

Basic file functions (read, write, seek, tell, close)
✔ Work


1) What is file handling in Python?

Answer: File handling is the process of creating, reading, writing, appending, and closing files using Python’s built-in functions like open().

2) What are the different file modes in Python?

Answer:

Mode	Meaning
r	Read (default)
w	Write (overwrite)
a	Append
x	Create new file
rb	Read binary
wb	Write binary
r+	Read & Write
3) What is the difference between read(), readline(), and readlines()?

Answer:

read() → Reads entire file

readline() → Reads one line

readlines() → Returns list of all lines

4) Why is with statement used in file handling?

Answer:
It automatically closes the file after execution and prevents memory leaks.

Example:

with open("file.txt", "r") as f:
    data = f.read()

5) What happens if you open a file in write mode that already exists?

Answer:
The file content will be overwritten.

6) Difference between write() and writelines()?

Answer:

write() → Writes a single string and returns number of characters.

writelines() → Writes multiple strings (list) but does NOT add newline automatically.

7) What is the difference between text mode and binary mode?

Answer:

Text mode (r, w) → Works with strings

Binary mode (rb, wb) → Works with bytes

Used for images, PDFs, Excel files, etc.

8) What is seek() and tell()?

Answer:

tell() → Returns current file pointer position

seek(offset) → Moves pointer to specific position

9) How do you check if a file exists?

Answer:

import os
os.path.exists("file.txt")

10) How to handle exceptions in file handling?

Answer:

try:
    with open("file.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("File not found")

11) What is the difference between r+, w+, and a+?

Answer:

r+ → Read & write (file must exist)

w+ → Read & write (overwrites file)

a+ → Read & append

12) How do you read a large file efficiently?

Answer:
Read line-by-line using a loop instead of read().

with open("file.txt") as f:
    for line in f:
        print(line)






Problem 1: Count number of lines in file
with open("file.txt") as f:
    count = sum(1 for _ in f)
print(count)

Problem 2: Count word frequency
from collections import Counter

with open("file.txt") as f:
    words = f.read().split()

print(Counter(words))

Problem 3: Remove duplicate lines
with open("file.txt") as f:
    lines = set(f.readlines())

with open("file.txt", "w") as f:
    f.writelines(lines)

Problem 4: Reverse file content
with open("file.txt") as f:
    lines = f.readlines()

with open("file.txt", "w") as f:
    f.writelines(reversed(lines))

How to ignore blank lines?

line_count = sum(1 for line in f if line.strip())


How to count characters excluding spaces?

char_count = sum(len(line.replace(" ", "")) for line in f)



👉 Count number of characters, words, and lines in a file

✅ 1. Count Number of Characters in a File
✔ Method 1 (Simple Way)
with open("file.txt", "r", encoding="utf-8") as f:
    content = f.read()
    char_count = len(content)

print("Number of characters:", char_count)


👉 Counts all characters including spaces and newline (\n).

✅ 2. Count Number of Words in a File
with open("file.txt", "r", encoding="utf-8") as f:
    content = f.read()
    words = content.split()
    word_count = len(words)

print("Number of words:", word_count)


👉 split() separates words by whitespace.

✅ 3. Count Number of Lines in a File
✔ Efficient Way (Recommended for Large Files)
with open("file.txt", "r", encoding="utf-8") as f:
    line_count = sum(1 for line in f)

print("Number of lines:", line_count)

✅ 4. Interview-Preferred Combined Solution (All in One)

This is the best answer in interviews 👇

with open("file.txt", "r", encoding="utf-8") as f:
    char_count = 0
    word_count = 0
    line_count = 0

    for line in f:
        line_count += 1
        char_count += len(line)
        word_count += len(line.split())

print("Characters:", char_count)
print("Words:", word_count)
print("Lines:", line_count)


Python - Day11
-------------------
✅ 1. Introduction to Object-Oriented Programming (OOP)
Object-Oriented Programming (OOP) is a programming paradigm where you structure your code using objects—these objects
represent real-world things and contain:

Data (variables) → called attributes

Functions (methods) → behaviors the object can perform

🔥 Why OOP?
-----------------
* Makes code modular and reusable
* Helps organize large programs
* Encourages code reusability via inheritance
* Models real-world entities

✅ 2. Classes and Objects


class Student():    ----class
    sid = 100, ------Attributes
    smarks = 50----Attibutes
    def sdetails(self):------Function
        print(f"Student id : {self.sid}, student marks : {self.smarks}")

s = Student()
s.sdetails()


✅ 3. __init__() Method (Constructor)

"""A constructor is a special method in a class that is automatically called when an object is created.
It is mainly used to initialize (assign values to) instance variables of the class."""

class Sinfo:

    # Constructor
    def __init__(self, sid, smarks):
        self.sid = sid
        self.smarks = smarks
        print(f"Student id : {self.sid}, Student marks : {self.smarks}")

    # Normal method
    def details(self,stuid1,stumarks1):
        self.stuid = stuid1
        self.stumarks=stumarks1
        print(f"Student id : {self.stuid}, Student marks : {self.stumarks}")


# Object creation (constructor runs automatically)
obj = Sinfo("1SI23CS413", 80)

# Calling normal method
obj.details('1si13cs420',95)

🔹 Types of Constructors in Python

Python supports two main types of constructors:

1️⃣ Default Constructor

A constructor without parameters (except self)

Automatically called when an object is created

Initializes default values

Example:
class Student:
    def __init__(self):
        self.sid = 0
        self.marks = 0
        print("Default constructor called")

obj = Student()
print(obj.sid, obj.marks)


Output:

Default constructor called
0 0

2️⃣ Parameterized Constructor

A constructor with parameters

Used to initialize instance variables with specific values

Example:
class Student:
    def __init__(self, sid, marks):
        self.sid = sid
        self.marks = marks
        print("Parameterized constructor called")

obj = Student("1SI23CS413", 80)
print(obj.sid, obj.marks)


Output:

Parameterized constructor called
1SI23CS413 80


✅ 4.Inheritance in Python (Complete Guide)


⭐ 1️⃣ Single Inheritance

Definition:
A child class inherits from only one parent class.

Syntax:

class Parent:
    pass

class Child(Parent):
    pass


Example:

class Parent:
    def greet(self):
        print("Hello from Parent")

class Child(Parent):
    def wish(self):
        print("Hello from Child")

c = Child()
c.greet()  # inherited from Parent
c.wish()   # own method


Output:

Hello from Parent
Hello from Child

⭐ 2️⃣ Multiple Inheritance

Definition:
A child class inherits from more than one parent class.

Syntax:

class Parent1:
    pass

class Parent2:
    pass

class Child(Parent1, Parent2):
    pass


Example:

class Mother:
    def mother_func(self):
        print("Mother method")

class Father:
    def father_func(self):
        print("Father method")

class Child(Mother, Father):
    def child_func(self):
        print("Child method")

c = Child()
c.mother_func()
c.father_func()
c.child_func()


Output:

Mother method
Father method
Child method

⭐ 3️⃣ Multilevel Inheritance

Definition:
A chain of inheritance where child inherits from parent, and another class inherits from the child.

Syntax:

class Grandparent:
    pass

class Parent(Grandparent):
    pass

class Child(Parent):
    pass


Example:

class Grandparent:
    def gp_method(self):
        print("Grandparent method")

class Parent(Grandparent):
    def p_method(self):
        print("Parent method")

class Child(Parent):
    def c_method(self):
        print("Child method")

c = Child()
c.gp_method()   # from Grandparent
c.p_method()    # from Parent
c.c_method()    # own method


Output:

Grandparent method
Parent method
Child method

⭐ 4️⃣ Hierarchical Inheritance

Definition:
Multiple child classes inherit from the same parent class.

Syntax:

class Parent:
    pass

class Child1(Parent):
    pass

class Child2(Parent):
    pass


Example:

class Parent:
    def show(self):
        print("Parent method")

class Child1(Parent):
    def c1(self):
        print("Child1 method")

class Child2(Parent):
    def c2(self):
        print("Child2 method")

c1 = Child1()
c2 = Child2()
c1.show()
c1.c1()
c2.show()
c2.c2()


Output:

Parent method
Child1 method
Parent method
Child2 method

⭐ 5️⃣ Hybrid Inheritance

Definition:
A combination of two or more types of inheritance (single, multiple, multilevel, hierarchical).

Example:

class A:
    def a_method(self):
        print("A method")

class B(A):
    def b_method(self):
        print("B method")

class C(A):
    def c_method(self):
        print("C method")

class D(B, C):
    def d_method(self):
        print("D method")

d = D()
d.a_method()  # from A
d.b_method()  # from B
d.c_method()  # from C
d.d_method()  # own method


Output:

A method
B method
C method
D method



️✅ 4. Encapsulation

Encapsulation is the concept of wrapping data (variables) and methods (functions) into a single unit (class)
and restricting direct access to some of the object’s components.

It helps in:

Data hiding (prevent external modification)

Controlling how data is accessed or modified

Improving security and maintainability of code

🔹 Key Points

Encapsulation is implemented using access specifiers:

Public → Accessible from anywhere

Protected → Accessible in class and subclasses (_variable)

Private → Accessible only inside class (__variable)

1️⃣ Public Members

Definition:
Public members are accessible from anywhere, both inside and outside the class.

Example:

class Student:
    def __init__(self, name, marks):
        self.name = name      # public
        self.marks = marks    # public

s = Student("Alice", 90)

# Accessing public variables
print(s.name)   # Alice
print(s.marks)  # 90

# Modifying public variables
s.marks = 95
print(s.marks)  # 95


✅ Public members are fully accessible and modifiable from outside the class.

2️⃣ Protected Members

Definition:
Protected members are accessible inside the class and its subclasses, but by convention should not be accessed directly from outside.

Prefix with single underscore _

Example:

class Student:
    def __init__(self, name, marks):
        self._name = name       # protected
        self._marks = marks     # protected

class Graduate(Student):
    def show_marks(self):
        print(f"Marks: {self._marks}")  # Access protected in subclass

s = Student("Bob", 85)
print(s._name)   # Accessible, but by convention should not be used directly

g = Graduate("Charlie", 95)
g.show_marks()   # Access protected via subclass


Output:

Bob
Marks: 95


⚠ Convention: _variable means “don’t access outside the class”, but Python allows it.

3️⃣ Private Members

Definition:
Private members are accessible only inside the class.

Prefix with double underscore __

Outside access will cause an AttributeError

Example:

class Student:
    def __init__(self, name, marks):
        self.__name = name       # private
        self.__marks = marks     # private

    def show_info(self):
        print(f"Name: {self.__name}, Marks: {self.__marks}")  # Access inside class

s = Student("Diana", 88)
s.show_info()   # Works

# print(s.__name)  # ❌ Error: AttributeError
# print(s.__marks) # ❌ Error: AttributeError

# Accessing private via name mangling (not recommended)
print(s._Student__name)  # Diana


Output:

Name: Diana, Marks: 88
Diana



✅ 5.Polymorphism
One name, many forms — the same function/method behaves differently for different objects.

 5.1 the number/type of arguments (overloading)
 5.2 the class in which it is implemented (overriding)

    **Polymorphism has 2 types:

    1.Compile-time Polymorphism → Method Overloading
    2.Runtime Polymorphism → Method Overriding

✅  6. Abstraction
Showing only the necessary details and hiding complex internal implementation.
✔ Why?
To reduce complexity.
✔ How in Python?
Using abstract classes and abstract methods (abc module).

"""🔹 1. Lambda Functions
    Syntax: lambda arguments: expression
    Examples:
        1.✔ Example 1: Add 10 to a number
        2.✔ Example 2: Multiply two numbers
        3.✔ Example 3: Sorting with lambda
"""

"""1️⃣ What is a Lambda Function in Python?

A lambda function is:
A small anonymous function (no name)
Defined using the keyword lambda
Can have any number of arguments
Can have only ONE expression
Expression result is returned automatically"""

# Q3️⃣ Can lambda have multiple arguments? Yes
# Q4️⃣ Can lambda return multiple values? : ❌ No (only one expression)
# Q5️⃣ Is lambda faster than normal function? ❌ No, ✔ It improves code readability, not performance
# Q6️⃣ Find square of each number
nums = [1, 2, 3, 4]
square = list(map(lambda x: x * x, nums))
print(square)
# Q7️⃣ Find even numbers
evennum = list(filter(lambda x: x % 2 == 0, nums))
print("Evennumbers:", evennum)
# Q8️⃣ Find maximum of two numbers
maxnum = [lambda a, b: a if a > b else b]
# Q9️⃣ Sort list of tuples by second value
data = [(1, 3), (4, 1), (2, 2)]
sorted_val = sorted(data, key=lambda x: x[1])
print("sorttuple is:", sorted_val)
# Q1️⃣0️⃣ Sort dictionary by values
d = {"a": 3, "b": 1, "c": 2}  # output  [('b', 1), ('c', 2), ('a', 3)]
dictvaluessort = sorted(d.items(), key=lambda x: x[1])
print("dict sorted by values:", dictvaluessort)
# when we want output like below
# dict sorted by values: {'b': 1, 'c': 2, 'a': 3}
d = {"a": 3, "b": 1, "c": 2}
dictvaluessort = dict(sorted(d.items(), key=lambda x: x[1]))
print("dict sorted by values:", dictvaluessort)

# # Q1️⃣0️⃣ reverse the string from list
list1 = [1, 2, 3, "Manju", 6, 7, "Nayana"]
finaloutput = [i[::-1] if isinstance(i, str) else i for i in list1]
print("Reversed :", finaloutput)

# using for loop
empty_list = []
for i in list1:
    if isinstance(i, str):
        empty_list.append(i[::-1])
    else:
        empty_list.append(i)

print("Reversed using for loop:", empty_list)

"""1️⃣ What is map() in Python?

map() is a built-in function used to:
Apply a function to each element of an iterable
Return a map object (iterator)
📌 Commonly used with:
lambda
existing functions
multiple iterables"""

"""Syntax
map(function, iterable1, iterable2, ...)
function → function to apply
iterable → list, tuple, set, etc.
Returns → map object"""

nums = [1, 2, 3, 4]

result = map(lambda x: x*x, nums)
print(list(result))

# 4️⃣ map() with Multiple Iterables (VERY IMPORTANT)
# 📌 Stops at shortest iterable in the case not equval list
a = [1, 2, 3]
b = [4, 5, 6]

result = map(lambda x, y: x + y, a, b)
print(list(result))

# 5️⃣ map() with Built-in Functions  change string to int
nums = ["1", "2", "3"]

print(list(map(int, nums)))

# 6️⃣ map() with String Data
names = ["manju", "python"]
print(list(map(str.upper, names)))

# Q3️⃣ Add two lists element-wise

list(map(lambda x, y: x + y, [1,2], [3,4]))

# Q4️⃣ Reverse only strings in a list using map
# Method 1
lst = [1, "Manju", 2, "Python"]

list(map(lambda x: x[::-1] if isinstance(x, str) else x, lst))

# Method 2 List Comphension
result = [i[::-1] if isinstance(i,str) else i for i in lst]
print(result)

# Q5️⃣ Find length of each word

list(map(len, ["Python", "Java"]))

# Q6️⃣ Multiply all numbers by 10
print("Using Map and Lambda",list(map(lambda x: x*10, [1, 2, 3])))
list1=[1,2,3]
finalres = [i*10 for i in list1]
print("Usingg list comphersion", finalres)

# 🔟 map() with Dictionary (IMPORTANT)
# Apply function to values

d = {"a": 1, "b": 2}

list(map(lambda x: x*2, d.values()))

"""1️⃣ What is filter() in Python?
filter() is a built-in function used to:
Select elements from an iterable
Based on a condition (function returning True/False)
Returns a filter object (iterator)
📌 Important:
filter() does NOT modify data, it only selects elements."""

"""Syntax
filter(function, iterable)
function → returns True / False
iterable → list, tuple, set, etc.
Returns → filter object"""

# 2️⃣ Basic Example
nums = [1, 2, 3, 4, 5, 6]

result = filter(lambda x: x % 2 == 0, nums)
print(list(result))

# 4️⃣ filter() Without Lambda (IMPORTANT)
#
# If function is None, filter() removes falsy values:

data = [0, 1, False, True, "", "Python", None]

print(list(filter(None, data))) # output [1, True, 'Python']

# 5️⃣ filter() with Strings
names = ["Python", "", "Java", None, "C"]
print(list(filter(None, names)))  # Output  ['Python', 'Java', 'C']

# 6️⃣ filter() with Dictionary (Interview)
# Filter dictionary values

d = {"a": 10, "b": 5, "c": 20}

result = dict(filter(lambda item: item[1] > 10, d.items()))
print(result)

# 🔟 Real Interview Question (Combined map + filter)
# Square only even numbers

nums = [1, 2, 3, 4, 5]

result = list(map(lambda x: x*x, filter(lambda x: x % 2 == 0, nums)))
print(result)


list1 = ['manju','nayana','sang','chin']
# Find the element which has more than three char

# final_list = [x for x in list1 if len(x)>4]
# final_list1 = list(filter(lambda x: len(x)> 4,list1 ))
#
# print(final_list)
# print(final_list1)


# 1.✔ Example 1: Keep even numbers
list_1 = [1,5,7,8,3,9,0,12,45]
# Method 1 using the filter with lambda
eve1 = filter(lambda x: x% 2 == 0, list_1)
print("Even numbers from the list is:",list(eve1))

# Method using list comphersion
even2 = [x for x in list_1 if x%2 ==0]
print("Even numbers from the list is:",even2)


✅ Definition of reduce() in Python

reduce() is a function from the functools module used to apply a
function cumulatively to the items of an iterable, reducing it to a single value.

Optional with initial value:

reduce(function, iterable, initial_value)

function → Takes two arguments
iterable → List, tuple, etc.
initial_value → Optional starting value

# ✅ Example 1: Sum of Numbers


# ✅ Example 1: Sum of Numbers

from functools import reduce
sum_value = reduce(lambda x,y:x + y,list_1)
print("Sum of list values",sum_value)

# Product of all elements
listlist = [1,6,8,4,9,10,34,56,45]
prod_value = reduce( lambda x,y : x * y, listlist)
print("Product of list values",prod_value)

# Find the max element from the list
max_ele = max(listlist)
print("Max element from the list is:",max_ele)

# using reduce method
max_ele_using_reduce = reduce(lambda x,y : x>y,listlist)
print("max element from the list using reduce",max_ele_using_reduce)

# Find the min element from the list
min_ele = min(listlist)
print("Min element from the list is:",min_ele)

from functools import reduce

listlist = [5, 2, 8, 1, 9]
min_ele_using_reduce = reduce(lambda x, y: x if x < y else y, listlist)
print("Min element from the list using reduce:", min_ele_using_reduce)

# ⃣ Count Total Characters in List of Strings
liststr = ["manju","hello"]
liststrcount = reduce(lambda x,y : x + len(y),liststr,0)
print("Total characters in list of strings is:",liststrcount)

lists = [[1, 2], [3, 4], [5, 6], [6, 8, 9]]
flat = reduce(lambda x, y: x + y, lists)
print("Flattened list:", flat)

✅ Solution 2: Handle Mixed Data (Lists + Integers)

If integers may appear, modify logic:

from functools import reduce

lists = [[1, 2], [3, 4], [5, 6], 5, 8, [6, 8, 9]]

flat = reduce(
    lambda x, y: x + (y if isinstance(y, list) else [y]),
    lists,
    []
)

print("Flattened list:", flat)
print("Sum of flattened values:", sum(flat))



















































