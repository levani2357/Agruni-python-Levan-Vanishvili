import math

def gamyofi(a,b):
    if 0 < a <= 10000 and 0 < b <= 10000:
        a1 = a/2
        a1 = math.floor(a1)
        b1 = b/2
        b1 = math.floor(b1)

        A = []
        for i in range(1,a1+1):
            if a % i == 0:
                A.append(i)
        A.append(a)

        B = []
        for j in range(1,b1+1):
            if b % j == 0:
                B.append(j)
        B.append(b)

        GCD = 0
        for number1 in A:
            for number2 in B:
                if number1 == number2:
                    if number1 > GCD:
                        GCD = number1
        return GCD


if __name__ == "__main__":
    x = int(input("enter a: "))
    y = int(input("enter b: "))
    print("GCD is: ", gamyofi(x,y))

    t = int(input("enter a: "))
    e = int(input("enter b: "))
    print("GCD is: ", gamyofi(t,e))