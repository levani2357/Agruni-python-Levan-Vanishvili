x = int(input("Enter a number: "))
if x <= 100:
    fibo = []
    fibo.append(0)

    if x > 1:
        fibo.append(1)
        if x > 2:
            i = 2
            while i < x:
                sum = fibo[i-1] + fibo[i-2]
                fibo.append(sum)
                i += 1
    print(fibo)
else:
    print("Number larger than 100 isn't allowed")