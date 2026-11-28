import random

my_list = []
for i in range(5):
    my_list.append(random.randint(1,4))

print(my_list)

new_list = []
for items in my_list:
    num = 1
    while num <= items:
        new_list.append(items)
        num += 1

print(f"new list: {new_list}")
print(f"length of a new list is: {len(new_list)}")