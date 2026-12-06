import math


def martivi(num):
    if num == 2:
        return True
    elif num > 2:
        temp = math.sqrt(num)
        temp = math.ceil(temp)
        T = 0
        for i in range(2,temp+1):
            if num % i == 0:
                T = 1
                return False
        if T == 0:
            return True


print("1", martivi(1))
print("2", martivi(2))
print("43", martivi(43))
print("25", martivi(25))
print("55", martivi(55))
print("20", martivi(20))