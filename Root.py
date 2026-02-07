from tkinter import *
import math

root = Tk()
root.title("Scientific Calculator")
root.resizable(False, False)


display = Entry(
    root,
    font=("Arial", 20),
    borderwidth=5,
    relief=RIDGE,
    justify="right"
)
display.grid(row=0, column=0, columnspan=6, padx=10, pady=10, ipady=10)


BTN_W = 6
BTN_H = 2

# Functions
def click(val):
    display.insert(END, val)

def clear():
    display.delete(0, END)

def equal():
    try:
        result = eval(display.get())
        display.delete(0, END)
        display.insert(0, result)
    except:
        display.delete(0, END)
        display.insert(0, "Error")

def sin():
    display.insert(0, math.sin(math.radians(float(display.get()))))

def cos():
    display.insert(0, math.cos(math.radians(float(display.get()))))

def tan():
    display.insert(0, math.tan(math.radians(float(display.get()))))

def log():
    display.insert(0, math.log10(float(display.get())))

def sqrt():
    display.insert(0, math.sqrt(float(display.get())))

# Buttons layout (row, col, text)
buttons = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3), ("sin",1,4), ("cos",1,5),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3), ("tan",2,4), ("log",2,5),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3), ("√",3,4), ("π",3,5),
    ("0",4,0), (".",4,1), ("=",4,2), ("+",4,3), ("C",4,4)
]

# Button creation
for (text, row, col) in buttons:
    if text == "=":
        Button(root, text=text, width=BTN_W*2, height=BTN_H,
               command=equal, bg="#4CAF50", fg="white")\
               .grid(row=row, column=col, columnspan=2, padx=5, pady=5)
    elif text == "C":
        Button(root, text=text, width=BTN_W, height=BTN_H,
               command=clear, bg="#f44336", fg="white")\
               .grid(row=row, column=col, padx=5, pady=5)
    elif text == "sin":
        Button(root, text=text, width=BTN_W, height=BTN_H,
               command=sin).grid(row=row, column=col, padx=5, pady=5)
    elif text == "cos":
        Button(root, text=text, width=BTN_W, height=BTN_H,
               command=cos).grid(row=row, column=col, padx=5, pady=5)
    elif text == "tan":
        Button(root, text=text, width=BTN_W, height=BTN_H,
               command=tan).grid(row=row, column=col, padx=5, pady=5)
    elif text == "log":
        Button(root, text=text, width=BTN_W, height=BTN_H,
               command=log).grid(row=row, column=col, padx=5, pady=5)
    elif text == "√":
        Button(root, text=text, width=BTN_W, height=BTN_H,
               command=sqrt).grid(row=row, column=col, padx=5, pady=5)
    elif text == "π":
        Button(root, text=text, width=BTN_W, height=BTN_H,
               command=lambda: click(str(math.pi))).grid(row=row, column=col, padx=5, pady=5)
    else:
        Button(root, text=text, width=BTN_W, height=BTN_H,
               command=lambda t=text: click(t)).grid(row=row, column=col, padx=5, pady=5)

root.mainloop()
