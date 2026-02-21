# To find each ovwels count
# Method 1
str1 = "Manjunatha M C Leaning AIEOU aeiou"
vowels = 'aeiouAEIOU'
#
# count = {i:str.count(i) for i in str if i in vowels}
#
# print (count)

# Method 2 using filter and with lamnda

# filtered = filter(lambda x:x  in vowels,str)
# for i in set(filtered):
#     print(i ,":" , str.count(i))


# Method using the counter

# from collections import Counter
# partial_out = Counter(str)
# for k, v in partial_out.items():
#     if k in vowels:
#         print(k , ":", v)


# Reverse a string using slicing method

# Method 1
# def reverse_str(s):
#     reversed_str = s[::-1]
#     print(reversed_str)
#
# reverse_str("Manjunatha M C")

# using for loop

# def reverse_str_loop(s):
#     rev_s = ""
#     for i in s:
#         rev_s = i + rev_s
#     print(rev_s)
#
# reverse_str_loop("Manjunatha M C")

# method 3 using join and reversed function

# def reverse_rever_fun(s):
#     rev_s = ''.join(reversed(s))
#     print(rev_s)
#
# reverse_rever_fun("Manjunatha M C")

# Method 4 using reduce fun
# from functools import reduce
# def rev_s_reduce(s):
#     rev_s = reduce(lambda x,y:y+x,s)
#     print(rev_s)
#
# rev_s_reduce("Manjunatha M C")



# Find the factorial of a number
# def fact(n,res=1):
#     if n == 0:
#         return res
#     else:
#         for i in range(1,n+1):
#             res = res*i
#         return res
#
# result = fact(5)
# print(result)

# Find the largest / smallest number in a list.
# using the built in func:

# def list_small_large_builft_fun(list1):
#     print("Biggest num is:",max(list1))
#     print("Smallest number from the list is:",min(list1))
#
# list_small_large_builft_fun([1,2,3,4,5,6,7,8,9])

# Method 2 using for loop
#
# def small_large_using_loog(list1):
#     big = list1[0]
#     small = list1[0]
#     for i in list1:
#         if i > big:
#             big = i
#         elif i < small:
#             small = i
#     print(f"Biggest num:{big} and Smallest num:{small}")
# small_large_using_loog([1,2,3,4,5,6,7,8,9])


# Count vowels in a string.
# def ovwels_count(str1):
#     cnt = 0
#     for i in str1:
#         if i in vowels:
#             cnt += 1
#     print("Total vowels in the string is:",cnt)
#
# ovwels_count("Manjunatha M C Leaning AIEOU aeiou")

# Check the number is prime or not

# def prime_check(n,cnt=0):
#     for i in range(1,n+1):
#         if n % i == 0:
#             cnt += 1
#     if cnt == 2:
#         print("The number is prime")
#     else:
#         print("The number is not prime")
#
# prime_check(4)

# Find duplicate elements in a list.
# def dup_list_ele(list1):
#     dup = []
#     for i in list1:
#         if list1.count(i)>1 and i not in dup:
#             dup.append(i)
#     print("Duplicate elements in the list are:",dup)
#
# dup_list_ele([1,2,3,4,5,6,7,8,9,1,2])


# Sum of digits of a number.
# def sum_of_digits(num,total=0):
#     for  i in str(num):
#         total  += int(i)
#     print("Sum of digits is:",total)
#
# sum_of_digits(12345)

# Remove duplicate characters from a string.

# def unique_str(str1):
#     unique_str = ""
#     for i in str1:
#         if i not in unique_str:
#             unique_str += i
#
#     print("Unique characters in the string is:",unique_str)
#
# unique_str("Manjunatha M C Leaning AIEOU aeiou")

# Find the second largest element in a list.

# def sec_largest(list1):
#     fin_list = list1.sort(reverse=True)
#     print("Second largest element in the list is:",list1[1])
#
# sec_largest([1,2,3,4,5,6,7,8,9])

# Count frequency of elements in a list.
from collections import Counter
# def list_each_ele_count(list1):
#     count = Counter(list1)
#     print("Frequency of each element in the list is:",count)
#
# list_each_ele_count([1,2,3,4,5,6,7,8,9,1,2])


# Sort a list without using sort().


#
# def sort_list_with_logic(list1):
#     for i in range(len(list1)):
#         for j in range(i+1,len(list1)):
#             if list1[i] > list1[j]:
#                 list1[i],list1[j] = list1[j], list1[i]
#     print(list1)
#
# sort_list_with_logic([5,2,9,1,5,6])
# using sort method

# def sort_list_using_sort_mth(list1):
#     list1.sort()
#     print('ascensing sort',list1)
#     list1.sort(reverse=True)
#     print('descending sort',list1)
#
# sort_list_using_sort_mth([5,2,9,1,5,6])


# word reverse
# def word_reverse(s):
#     middle_res = s.split()
#     final_res = ''.join(reversed(middle_res))
#     print(final_res)
#
# word_reverse("Manjunatha M C Leaning AIEOU aeiou")
#
# def find_min_mx_value_dict(d):
#     min_value = min(d,key=d.get)
#     max_value = max(d,key=d.get)
#     print(f" min  key and values are {min_value} : {d[min_value]} and max key and values are {max_value} : {d[max_value]}")
#
# find_min_mx_value_dict({"a": 10, "b": 20, "c": 5, "d": 15})

# # sort the dict by key and valyes
# def sort_dict_by_key_values(d):
#     sorted_key = dict(sorted(d.items(),key= lambda x: x[0]))   # by default ascending
#     print("dict sorted by key is:",sorted_key)
#     sorted_values = dict(sorted(d.items(),key = lambda x: x[1]))  # by default ascending
#     print("dict sorted by values is:",sorted_values)
#
#     desc_sor_key = dict(sorted(d.items(),key=lambda x:x[0],reverse=True))
#     print("dict sorted by key in descending order is:",desc_sor_key)
#     desc_sort_values = dict(sorted(d.items(),key=lambda x:x[1],reverse=True))
#     print("dict sorted by values in descending order is:",desc_sort_values)
#
# sort_dict_by_key_values({"a": 10, "b": 20, "c": 5, "d": 15})


# Remove duplicate values from a dictionary.

# def rem_dup_value_dict(d,v):
#     seen = set()
#     unique_dict = {}
#     for k,v in d.items():
#         if v not in seen:
#             seen.add(v)
#             unique_dict[k] = v
#
#     print("unique dict is:",unique_dict)
#
# rem_dup_value_dict({"a": 10, "b": 20, "c": 5, "d": 15, "e": 10},10)
#
# # print key and valye present in dict
# def check_key_valye_in_dict(d,k,v):
#     if k in d:
#         print(f"key {k} is present in the dict")
#     else:
#         print(f"key {k} is not present in the dict")
#     if v in d.values():
#         print(f"value {v} is present in the dict")
#     else:
#         print(f"value {v} is not present in the dict")
#
# check_key_valye_in_dict({"a": 10, "b": 20, "c": 5, "d": 15}, "a", 50)


# print(10 and 20)
# print(10 and 10)
#
# dict = {"id": [10,30,40], "city":["BNG","CHI","HYD","PNE"] , "Name": ["Manju","Raju","Suresh","Kumar"]}

# #out:
# a = 10
# a = 30
# a = 40

# for i,j in zip(dict["id"],dict["Name"]):
#     print(f"id = {i}, name = {j}")

# from itertools import zip_longest
# for a,b,c in zip_longest(dict["id"],dict["Name"],dict["city"]):
#     print(f"id = {a}, name = {b}, city = {c}")


list1= [1,2,3,4,5,6,7,8,9,1,2,3,4,5,6,7,8,9,10]

# find the distinct elements from the list

# unique_ele = []
# for i in list1:
#     if i not in unique_ele:
#         unique_ele.append(i)
#
# print("Unique elements from the list is:",unique_ele)
#
# uniq_list = set(list1)
# print("Unique elements from the list is:",list(uniq_list))
#
# dup = list([x for x in list1 if list1.count(x) > 1])
# print("Unique elements from the list is:",dup)


matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]


# final_res = [num for row in matrix for num in row if num%2==0]
# print(final_res)
#
# # ❓ Retrieve all elements greater than 2
# data = [[1, 2], [3, 4, 5], [6]]
#
# final_1 = [num for row in data for num in row if num>2]
# print(final_1 )
#
#
# # ❓ Retrieve words with length > 3
# words = [["apple", "bat"], ["cat", "dog"], ["elephant"]]
#
# final_2 = [word for row in words for word in row if len(word)>3]
# print(final_2)
#


# from datetime import time , date,datetime, timedelta
# from dateutil import relativedelta
# t = time(13,20,10,2000)
# print(t.hour,t.minute,t.second,t.microsecond)
# d = date(2026, 0o2, 16)
# print(d.month,d.year,d.day,d.weekday(),d.isoweekday())
# print(d.today())
# dt = datetime(2026, 0o2, 16, 13, 20, 10, 2000)
# print(dt.now(), dt.year, dt.month, dt.day, dt.hour, dt.minute, dt.second, dt.microsecond)
# print(dt.now(), dt.now().hour, dt.now().minute, dt.now().second, dt.now().microsecond)

# class Student():
#     sid = 100,
#     smarks = 50
#
#     def sdetails(self):
#         print(f"Student id : {self.sid}, student marks : {self.smarks}")
#
#
# s = Student()
# s.sdetails()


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




#2.✔ Example 2: Keep strings with length > 3
string1 = ['Manjunatha','M C','Leaning','AIEOU','aeiou']
# Method 1 using filter and lambda
str1 = list(filter(lambda x:len(x)>4,string1))
print("Words with length > 3:",str1)

# Method 2 using list comphresion
str2 = [x for x in string1 if len(x)>4]
print("Words with length > 3:",str2)

#3.✔ Example 3: Keep positive numbers

numbers = [10,20,-30,-1,45,78]
# Method 1 using the filter and lambda
pos1 = list(filter(lambda x: x>0,numbers))
print("positive numbes are :",pos1)

# Method 2
pos2 = [x for x in numbers if x>0]
print("positive numbes are :",pos2)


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










