A = input()
B = input()

A = A.lower()
B = B.lower()

num = 0
letters = list(A)
for char in B:
    if char in letters:
        letters.remove(char)
    else:
        print("NO")
        break
else:
    print("YES")