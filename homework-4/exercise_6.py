#ამოცანის პირობაში არ არის მოთხოვნილი ფუნქციების
#გამოყენება, ამიტომ პირდაპირ დავწერ კოდს ფუნქციების გარეშე

x = input("enter action e/d: ")
while x != "e" and x != "d":
    x = input("enter action e/d: ")

text = input("enter text: ")

row1 = "qwertyuiop"
row2 = "asdfghjkl"
row3 = "zxcvbnm"

new_text = ""

if x == "e":
    for i in text:
        if i.islower():
            if i in row1:
                if i == "p":
                    new_text = new_text + "q"
                else:
                    x=row1.find(i)
                    new_text = new_text + row1[x+1]
            elif i in row2:
                if i == "l":
                    new_text = new_text + "a"
                else:
                    x=row2.find(i)
                    new_text = new_text + row2[x+1]
            elif i in row3:
                if i == "m":
                    new_text = new_text + "z"
                else:
                    x=row3.find(i)
                    new_text = new_text + row3[x+1]
        else:
            new_text = new_text + i


else:
    for i in text:
        if i.islower():
            if i in row1:
                if i == "q":
                    new_text = new_text + "p"
                else:
                    x=row1.find(i)
                    new_text = new_text + row1[x-1]
            elif i in row2:
                if i == "a":
                    new_text = new_text + "l"
                else:
                    x=row2.find(i)
                    new_text = new_text + row2[x-1]
            elif i in row3:
                if i == "z":
                    new_text = new_text + "m"
                else:
                    x=row3.find(i)
                    new_text = new_text + row3[x-1]
        else:
            new_text = new_text + i


print(new_text)