x = input("enter text: ")

x = x.lower()

my_list = []
for char in x:
    if char.isalpha():
        my_list.append(char)

num = len(my_list) // 2
A = 1
for i in range(num):
    if my_list[i] != my_list[-i-1]:
        print("NOT PALINDROME")
        A = 0
        break
if A == 1:
    print("PALINDROME")