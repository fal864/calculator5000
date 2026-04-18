from tkinter import *
import os
import math
import random

a = ""
b = ""
c = ""
t = 1
g = 1
k = 0
m = 0
j = 0
ca = ""
y = ""
x = 0
n = 0
nx = 0
za = 0

path = "history.txt"
history_list = []

def onebtn():
    global a, b, g, t, m
    if g == 1:
        a = a + "1"
        m = 1
        lab.config(text = f"{a}")
    elif t == 1 and g == 2:
        b = b + "1"
        lab.config(text = f"{a} {c} {b}")
def twobtn():
    global a, b, g
    if g == 1:
        a = a + "2"
        lab.config(text = f"{a}")
    elif t == 1 and g == 2:
        b = b + "2"
        lab.config(text = f"{a} {c} {b}")
def thbtn():
    global a, b, g, t
    if g == 1:
        a = a + "3"
        lab.config(text = f"{a}")
    elif t == 1 and g == 2:
        b = b + "3"
        lab.config(text = f"{a} {c} {b}")
def forbtn():
    global a, b, g, t
    if g == 1:
        a = a + "4"
        lab.config(text = f"{a}")
    elif t == 1 and g == 2:
        b = b + "4"
        lab.config(text = f"{a} {c} {b}")
def fivebtn():
    global a, b, g, t
    if g == 1:
        a = a +"5"
        lab.config(text = f"{a}")
    elif t == 1 and g == 2:
        b = b + "5"
        lab.config(text = f"{a} {c} {b}")
def sixbtn():
    global a, b, g, t
    if g == 1:
        a = a + "6"
        lab.config(text = f"{a}")
    elif t == 1 and g == 2:
        b = b + "6"
        lab.config(text = f"{a} {c} {b}")
def sevebtn():
    global a, b, g, t
    if g == 1:
        a = a + "7"
        lab.config(text = f"{a}")
    elif t == 1 and g == 2:
        b = b + "7"
        lab.config(text = f"{a} {c} {b}")
def eahbtn():
    global a, b, g, t
    if g == 1:
        a = a + "8"
        lab.config(text = f"{a}")
    elif t == 1 and g == 2:
        b = b + "8"
        lab.config(text = f"{a} {c} {b}")
def ninebtn():
    global a, b, g, t
    if g == 1:
        a = a + "9"
        lab.config(text = f"{a}")
    elif t == 1 and g == 2:
        b = b + "9"
        lab.config(text = f"{a} {c} {b}")
def zerobtn():
    global a, b, g, t
    if g == 1:
        a = a + "0"
        lab.config(text = f"{a}")
    elif t == 1 and g == 2:
        b = b + "0"
        lab.config(text = f"{a} {c} {b}")
def plbtn():
    global c, g, a
    if g == 1:
        c = "+"
        g = 2
        lab.config(text = f"{a} {c}")
def minbtn():
    global c, g, a, b
    if g == 1:
        if a == "":
            a = "-"
            lab.config(text=f"{a} {c}")
        else:
            c = "-"
            g = 2
            lab.config(text = f"{a} {c}")
    elif g == 2:
        if b == "":
            b = "-"
            lab.config(text=f"{a} {c} {b}")
def mullbtn():
    global c, g, a
    if g == 1:
        c = "*"
        g = 2
        lab.config(text = f"{a} {c}")
def dibtn():
    global c, g, a
    if g == 1:
        c = "/"
        g = 2
        lab.config(text = f"{a} {c}")
def debtn():
    global c, g, a
    if g == 1:
        c = "**"
        g = 2
        lab.config(text = f"{a} {c}")
def sbtn():
    global c, g, a, t
    if g == 1:
        c = "//"
        g = 2
        t = 2
        lab.config(text = f"{a}{c} ")
def sibtn():
    global c, g, a, t
    if g == 1:
        c = "sin"
        g = 2
        t = 2
        lab.config(text = f"{c}{a}")
def cobtn():
    global c, g, a, t
    if g == 1:
        c = "cos"
        g = 2
        t = 2
        lab.config(text = f"{c}{a}")
def tgbtn():
    global c, g, a, t
    if g == 1:
        c = "tan"
        g = 2
        t = 2
        lab.config(text = f"{c}{a}")
def robtn():
    global c, g, a, t
    if g == 1:
        c = "rou"
        g = 2
        t = 2
        lab.config(text = f"{c}{a}")
def delbtn():
    global c, g, a, t, b, j
    if a != "":
        a = ""
        b = ""
        c = ""
        t = 1
        g = 1
        v = 0
        j = 0
    elif j == 5:
        root.withdraw()
        hell.deiconify()
        gaddemm()

        hell.after(1000, gaddemm)
        hell.mainloop()
    else:
        j = j + 1
        lab.config(text = "")
def entbtn():
    global a, b, c, g, t, k
    if c == "+":
        k = float(a) + float(b)
        t = 2
        lab.config(text = f"{a} {c} {b} = {k}")
        k = str(k)
        history_list.append(k)
        file = open(path, "w")
        file.write("\n".join(history_list))
        file.close()
    elif c == "-":
        k = float(a) - float(b)
        t = 2
        lab.config(text = f"{a} {c} {b} = {k}")
        k = str(k)
        history_list.append(k)
        file = open(path, "w")
        file.write("\n".join(history_list))
        file.close()
    elif c == "*":
        k = float(a) * float(b)
        t = 2
        lab.config(text = f"{a} {c} {b} = {k}")
        k = str(k)
        history_list.append(k)
        file = open(path, "w")
        file.write("\n".join(history_list))
        file.close()
    elif c == "/" and float(b) != 0:
        k = float(a) / float(b)
        t = 2
        lab.config(text = f"{a} {c} {b} = {k}")
        k = str(k)
        history_list.append(k)
        file = open(path, "w")
        file.write("\n".join(history_list))
        file.close()
    elif c == "/" and float(b) == 0:
        t = 2
        lab.config(text = "no.")
    elif c == "**":
        k = float(a) ** float(b)
        t = 2
        lab.config(text = f"{a} {c} {b} = {k}")
        k = str(k)
        history_list.append(k)
        file = open(path, "w")
        file.write("\n".join(history_list))
        file.close()
    elif c == "//" and float(a)>-1:
        k = math.sqrt(float(a))
        t = 2
        k = str(k)
        history_list.append(k)
        file = open(path, "w")
        file.write("\n".join(history_list))
        file.close()
        lab.config(text = f"{a} = {k}")
    elif c == "//" and float(a) <= -1:
        lab.config(text = "no.")
        t = 2
    elif c == "sin":
        p = float(a) * math.pi / 180
        k = math.sin(p)
        k = round(k, 3)
        t = 2
        k = str(k)
        history_list.append(k)
        file = open(path, "w")
        file.write("\n".join(history_list))
        file.close()
        lab.config(text = f"{c}{a} = {k}")
    elif c == "cos":
        p = float(a) * math.pi / 180
        k = math.cos(p)
        k = round(k, 3)
        t = 2
        lab.config(text = f"{c}{a} = {k}")
        k = str(k)
        history_list.append(k)
        file = open(path, "w")
        file.write("\n".join(history_list))
        file.close()
    elif c == "tan":
        p = float(a) * math.pi / 180
        k = math.tan(p)
        k = round(k, 3)
        t = 2
        lab.config(text = f"{c}{a} = {k}")
        k = str(k)
        history_list.append(k)
        file = open(path, "w")
        file.write("\n".join(history_list))
        file.close()
    elif c == "rou":
        k = round(float(a), 3)
        lab.config(text = f"{c}{a} = {k}")
        k = str(k)
        history_list.append(k)
        file = open(path, "w")
        file.write("\n".join(history_list))
        file.close()
def pbtn():
    global c, g, a, b
    if g == 1:
        if a != "":
            a = a + "."
            lab.config(text = a)
    elif g == 2:
        if b != "":
            b = b + "."
            lab.config(text = f"{a} {c} {b}")
def gaddemm():
    global ca, x, n, y, nx, za
    n = random.randint(1, 50)
    x = random.randint(1, 50)
    y = random.choice(["+", "-"])
    lab2.config(text=f"{n} {y} {x} = ")
    if y == "+":
        nx = n + x
    if y == "-":
        nx = n - x
def gomoceku():
    global nx, ca, za
    ca = ent.get()
    if float(ca) == nx:
        za = za + 1
        print(za)
        gaddemm()
    else:
        za = za - 1
        print(za)
        gaddemm()
    ent.delete(0, END)
    if za == 10:
        lab2.config(text="You win")
        hell.after(2000, geisha)

    elif za == -10:
        lab2.config(text="You lose")
        hell.after(2000, geisha)
def geisha():
    global za, j
    hell.withdraw()
    root.deiconify()
    j = 0
    za = 0


root = Tk()
root.title("Calculator5000")
root.geometry("550x650")
root.config(bg = "black")

for s in range(6):
    root.grid_rowconfigure(s, weight = 1)
for i in range(5):
    root.grid_columnconfigure(i, weight = 1)

lab = Label(root, text = "", bg = "black", fg = "white", font = ("Arial", 40))
lab.grid(row = 0, column = 0, columnspan = 5, rowspan = 2, sticky = "nsew")


hell = Toplevel(root)
hell.title("Hellgame")
hell.geometry("300x200")
hell.config(bg="black")
hell.resizable(False, False)
lab2 = Label(hell, text = "", fg = "white", bg = "black", font = ("Arial", 20), width = 20)
lab2.pack(pady = 10)
ent = Entry(hell)
ent.pack(pady = 10)
conbtn = Button(hell, text = "ent", bg = "gray", fg = "white", command = gomoceku)
conbtn.pack(pady = 10)
hell.withdraw()

btn1 = Button(root, text = "1", bg = "gray", fg = "white", font = ("Arial", 30), command = onebtn)
btn2 = Button(root, text = "2", bg = "gray", fg = "white", font = ("Arial", 30), command = twobtn)
btn3 = Button(root, text = "3", bg = "gray", fg = "white", font = ("Arial", 30), command = thbtn)
btn4 = Button(root, text = "4", bg = "gray", fg = "white", font = ("Arial", 30), command = forbtn)
btn5 = Button(root, text = "5", bg = "gray", fg = "white", font = ("Arial", 30), command = fivebtn)
btn6 = Button(root, text = "6", bg = "gray", fg = "white", font = ("Arial", 30), command = sixbtn)
btn7 = Button(root, text = "7", bg = "gray", fg = "white", font = ("Arial", 30), command = sevebtn)
btn8 = Button(root, text = "8", bg = "gray", fg = "white", font = ("Arial", 30), command = eahbtn)
btn9 = Button(root, text = "9", bg = "gray", fg = "white", font = ("Arial", 30), command = ninebtn)
btn0 = Button(root, text = "0", bg = "gray", fg = "white", font = ("Arial", 30), command = zerobtn)
plusbtn = Button(root, text = "+", bg = "gray", fg = "white", font = ("Arial", 30), command = plbtn)
minusbtn = Button(root, text = "-", bg = "gray", fg = "white", font = ("Arial", 30), command = minbtn)
mulbtn = Button(root, text = "*", bg = "gray", fg = "white", font = ("Arial", 30), command = mullbtn)
divbtn = Button(root, text = "/", bg = "gray", fg = "white", font = ("Arial", 30), command = dibtn)
degbtn = Button(root, text = "**", bg = "gray", fg = "white", font = ("Arial", 30), command = debtn)
srbtn = Button(root, text = "//", bg = "gray", fg = "white", font = ("Arial", 30), command = sbtn)
sinbtn = Button(root, text = "sin", bg = "gray", fg = "white", font = ("Arial", 30), command = sibtn)
cosbtn = Button(root, text = "cos", bg = "gray", fg = "white", font = ("Arial", 30), command = cobtn)
tanbtn = Button(root, text = "tan", bg = "gray", fg = "white", font = ("Arial", 30), command = tgbtn)
entbtn = Button(root, text = "Ent", bg = "gray", fg = "white", font = ("Arial", 30), command = entbtn)
roubtn = Button(root, text = "rou", bg = "gray", fg = "white", font = ("Arial", 30), command = robtn)
delbtn = Button(root, text = "dl", bg = "gray", fg = "white", font = ("Arial", 30), command = delbtn)
pbtn = Button(root, text = ".", bg = "gray", fg = "white", font = ("Arial", 30), command = pbtn)

btn1.grid(row = 3, column = 0, sticky = "nsew")
btn2.grid(row = 3, column = 1, sticky = "nsew")
btn3.grid(row = 3, column = 2, sticky = "nsew")
btn4.grid(row = 3, column = 3, sticky = "nsew")
btn5.grid(row = 3, column = 4, sticky = "nsew")
btn6.grid(row = 4, column = 0, sticky = "nsew")
btn7.grid(row = 4, column = 1, sticky = "nsew")
btn8.grid(row = 4, column = 2, sticky = "nsew")
btn9.grid(row = 4, column = 3, sticky = "nsew")
btn0.grid(row = 4, column = 4, sticky = "nsew")
degbtn.grid(row = 2, column = 4, sticky = "nsew")
divbtn.grid(row = 2, column = 3, sticky = "nsew")
mulbtn.grid(row = 2, column = 2, sticky = "nsew")
minusbtn.grid(row = 2, column = 1, sticky = "nsew")
plusbtn.grid(row = 2, column = 0, sticky = "nsew")
srbtn.grid(row = 2, column = 5, sticky = "nsew")
roubtn.grid(row = 3, column = 5, sticky = "nsew")
sinbtn.grid(row = 5, column = 0,columnspan = 1, sticky = "nsew")
cosbtn.grid(row = 5, column = 1, columnspan = 1, sticky = "nsew")
tanbtn.grid(row = 5, column = 2, columnspan = 1, sticky = "nsew")
entbtn.grid(row = 5, column = 4, columnspan = 2, sticky = "nsew")
pbtn.grid(row = 5, column = 3, sticky = "nsew")
delbtn.grid(row = 4, column = 5, sticky = "nsew")
root.mainloop()