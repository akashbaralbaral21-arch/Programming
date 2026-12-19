# from tkinter import *
# root= Tk()
# root.geometry("300x300")
# def login(fruits):
#     print(f"{fruits}")
# btn = Button(text="1", command=lambda : login(1))
# btn.pack(side="right")
# btn = Button(text="2", command=lambda : login(2))
# btn.pack()
# mainloop()
# # result=lambda : print("hello")
# # print(result())


# # using lambda function which takes 2 input from the user and calculate the sum of that number.

# result = lambda x,y: x+y
# print(result(10,20))
# result = (lambda x,y:x+y)(10,20)
# print(result)

# x=10
# y=20
# x,y=10,20
# x=y=20
# result=(lambda x,y:x+y)
# print(result(x,y))

# account_holders = ["ram", "sita", "hari"]
# uppercase_accounts = []
# for account in account_holders:
#     uppercase_accounts.append(account.upper())
# print(uppercase_accounts)

# map(lambda x: x.upper(),account_holders)
# print(list(result))

# email = ['ram  @gmail.com', 'shyam @ gmail . com']
# expected_output = []
# for i in email:
#     expected_output.append(i.replace(" ", ""))
# print(expected_output)

# account_holders = ["ram", "sita", "hari"]
# uppercase_accounts = []
# for account in account_holders:
#     uppercase_accounts.append(account.title())
# print(uppercase_accounts)

# number=[1,2,3,4,5,6,7]
# odd=[]
# for i in number:
#     if i%2!=0:
#         odd.append(i)
# print(odd)

# number=[1,2,3,4,5,6,7]
# result=filter(lambda x :x%2!=0, number )
# print(list(result))

# number=[1,2,3,4,5,6,7]
# result=filter(lambda x :x>3, number )
# print(list(result))

# name =["ram", "sita", "hari", "laxmi prasad", "shyam"]
# result=filter(lambda x : len(x)>3, name)
# print(list(result))

# name =["ram", "sita", "hari", "laxmi prasad", "shyam"]
# result=filter(lambda x : x.startswith("r") or  x.startswith("s"), name)
# print(list(result))

# numbers = [3,4,5,6,7,8,9]
# sum=0
# for i in numbers:
#     sum+=i
# print(sum)   

# from functools import reduce
# numbers = [3,4,5,6,7,8,9]
# result=reduce(lambda x,y: x+y, number)
# print(result)
from functools import reduce
numbers = [1,2,3,4,5,6,7,8,9,10]
result = reduce(lambda x,y: x+y, map(lambda x:x*2, filter(lambda x:x%2==0, numbers)))
print(result)
