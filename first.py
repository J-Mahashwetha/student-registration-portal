# print("hi")
# """"variables"""
# x=10
# print(x)
# """input and method"""
# name=input("enter your name")
# print(name)
# """operators"""
# c=7
# d=5
# sum=c+d
# print(sum)
# a=int(input("enter the first input"))
# b=int(input("enter the second input "))
# print(a-b)
# """comparison operator"""
# """assignment operator"""
# += -= *=
# """ conditional statements"""
# age=18
# if age>=18:
#     print('eligible')
# else:
#     print('not eligible')
# a=10
# if a==5:
#     print("a is 5")
# elif a<5:
#     print("a is lessthan 5")
# else:
#     print("a is not 5,not less than 5")
# """loops"""
# for i in range(1,10):
#     print(i)
# a=[1,2,3]
# for i in a: 
#     print(i)
#      """ while loop"""
# x=1
# while x<=5:
#     print(x)
#     x+=1 
# multiplication of 3 using for loop
# j=3
# for i in range(1,11):
#     print(f'{i}x{j}={i*j}')
#     """functions"""
# def add(a,b):
#     print(a)
#     print(b)
# add("alice",2)        
# def add(a,b):
#     result=a+b
#     return result

# x=add(5,10)
# print(x)
"""dir"""
a="hello world"
# print(dir(a))
"""Indexing"""
# print(a[0])
"""negative indexing"""
# print(a[-1])
# print(a[-2])
"""Slicing"""
# print(a[0:5])
# print(a[0:6])
# print(a[0:7])
# print(a[0:-1])
# print(a[:4])
# print(a[1:])
# print(a[:])
"""methods"""
# print(len(a))
# print(a.upper())
# print(a.lower())
# print(a.title())
# print(a.capitalize())

# print(a.islower())
# print(a.isupper())
# print(a.replace("world","python"))
"""STRIPS"""
# print(a.strip())
# print(a.lstrip())
# print(a.rstrip())


# print(a.startswith('h'))
# print(a.endswith('d'))
# """string formatting"""
# name="Alice"
# age=30
# print(f"my name is {name} and age is {age}")
# first="john"
# last="don" 
# full=first +" "+last
# print(full)
#efficient for multiple strings
# parts=["Hello","world","from","python"]
# sentence=" ".join(parts)
# print(sentence)
"""LISTS"""
b=[1,2,3,4,3]

# print(dir(b))
# print(b[-1])
# print(b[0:3])

# b.append(4)
# print(b)

# b.insert(1,5)
# print(b)

#to add multiple values in list
# b.extend([6,9,4])
# print(b)


# """ to remove"""
# b.remove(2)
# print(b)
#""""pop"""
# c=b.pop()
# print(c)

# c1=b.pop(0)
# print(c1)
""" clear the list"""
# b.clear()
# print(b)
# print(len(b))

# print(b.index(2))
# print(b.count(3))
 
# """sort the list"""
# b.sort()
# print(b)

# """reverse the list"""
# b.reverse()
# print(b)
""" for loop in list"""
# for i in b:
#     print(b)

# s="python"
# r=[]
# for i in s:
#     r.append(i)
# print(r)

#another method using list

# c=list(s)
# print(c)

#list comprehension(simple method)
# syntax: x=[expression for i in iterable if condition]

# s='python'
# x=[i for i in s]
# print(x)

#string to list -split()

# e="hello"
# r=e.split()
# print(r)
# e="h,e,l,l,o"
# r=e.split(",")
# print(r)
# """TUPLE"""
color=('red','green','blue','yellow')
# print(color[0])
# print(color[-1])
# print(color[0:2])

# #tuple to list
# y=list(color)
# print(y)

# #to find length
# print(len(color))
# print(color.index('blue'))
# print(color.count('blue')
#to delete tuple:
# del color
# #LIST TO TUPLE
# m=[1,2,3,4]
# d=tuple(m)
# print(d)

"""SET"""
num={1,2,3,3,4}
# print(num)

# print(len(num))

# num.add(5)
# print(num)
# num.update([5,6,7])
# print(num)
# num.remove(4)
# print(num)
# num.discard(2)
# print(num)
# num.discard(5)
# print(num)
# num.clear()
# print(num)

"""UNION"""
r={1,2,3,4,5,6,7,8}
w={3,4,5,6,9}
# b=r.union(w)
# print(b)
# b=r.intersection(w)
# print(b)
# b=r.difference(w)
# print(b)
# b=r.symmetric_difference(w)
# print(b)
  
set1={1,2,3,4,5,6} -superset
set2={1,2,3}       -subset
