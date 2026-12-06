import random
import math

def fun(n):
    counter = 0
    for i in range(n):
        a = round(random.random(),7)
        b = round(random.random(),7)
        c = math.sqrt(a**2 + b**2)
        if c <= 1:
            counter += 1
    print()
    print(counter)
    print(counter*4/n)

fun(10)
fun(100)
fun(1000)
fun(100000)
fun(1000000)

#შეინიშნება ის, რომ გამოსახულება მიისწაფის π-სკენ