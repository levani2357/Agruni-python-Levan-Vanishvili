from exercise_2 import gamyofi

def jeradi(a,b):
    if  0 < a <= 10000 and 0 < b <= 10000:
        F = a*b/gamyofi(a,b)
        return F

if __name__ == "__main__":
    x = int(input("enter a: "))
    y = int(input("enter b: "))
    print("LCM is: ", jeradi(x,y))

    p = int(input("enter a: "))
    q = int(input("enter b: "))
    print("LCM is: ", jeradi(p,q))