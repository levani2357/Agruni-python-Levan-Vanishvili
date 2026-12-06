#ამოცანის პირობაში არ იყო მითითებული რომ
#შესაყვანი მატრიცები ყოველ ჯერზე განსხვავებული
#დაგენერირდეს, ამიტომ სტატიკურად ერთი წყვილი მატრიცისთვის ავაწყე კოდი
A = [1,3,10]
B = [0,4,7,9]

def fun(x,y,z=False):
    new_list = []
    if z == False:
        x = x + y
        num1 = len(x)
        for i in range(num1):
            num2 = len(x)
            temp = x[0]
            for j in range(num2):
                if x[j] < temp:
                    temp = x[j]
            new_list.append(temp)
            x.remove(temp)

    if z == True:
        x = x + y
        num1 = len(x)
        for i in range(num1):
            num2 = len(x)
            temp = x[0]
            for j in range(num2):
                if x[j] > temp:
                    temp = x[j]
            new_list.append(temp)
            x.remove(temp)

    return new_list


Z = fun(A,B)
print(Z)
T = fun(A,B,True)
print(T)