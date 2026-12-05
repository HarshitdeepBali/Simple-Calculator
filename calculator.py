import tkinter as tk
from tkinter import ttk
window = tk.Tk()
window.title("A Simple Calculator")
window.geometry("300x400")
e = tk.Entry(window,width=40,borderwidth='10')
e.place(x=0,y=0)

def click(num):
    result=e.get()
    e.delete(0,'end')
    e.insert(0,str(result)+ str(num))

b = ttk.Button(text="1",width=12,command=lambda:click(1))
b.place(x=10,y=80)
b = ttk.Button(text="2",width=12,command=lambda:click(2))
b.place(x=80,y=80)
b = ttk.Button(text="3",width=12,command=lambda:click(3))
b.place(x=150,y=80)
b = ttk.Button(text="4",width=12,command=lambda:click(4))
b.place(x=10,y=120)
b = ttk.Button(text="5",width=12,command=lambda:click(5))
b.place(x=80,y=120)
b = ttk.Button(text="6",width=12,command=lambda:click(6))
b.place(x=150,y=120)
b = ttk.Button(text="7",width=12,command=lambda:click(7))
b.place(x=10,y=160)
b = ttk.Button(text="8",width=12,command=lambda:click(8))
b.place(x=80,y=160)
b = ttk.Button(text="9",width=12,command=lambda:click(9))
b.place(x=150,y=160)
b = ttk.Button(text="0",width=12,command=lambda:click(0))
b.place(x=10,y=200)

def add():
    n1=e.get()
    global i
    global math
    math="addition"
    i=int(n1)
    e.delete(0,'end')

b = ttk.Button(text="+",width=12,command=add)
b.place(x=80,y=200)

def subtract():
    n1=e.get()
    global i
    global math
    math = "subtraction"
    i=int(n1)
    e.delete(0,'end')

b = ttk.Button(text="-",width=12,command=subtract)
b.place(x=150,y=200)

def multiply():
    n1=e.get()
    global i
    global math
    math = "multiplication"
    i=int(n1)
    e.delete(0,'end')

b = ttk.Button(text="*",width=12,command=multiply)
b.place(x=10,y=250)

def div():
    n1=e.get()
    global i
    global math
    math = "division"
    i=int(n1)
    e.delete(0,'end')
b = ttk.Button(text="/",width=12,command=div)
b.place(x=80,y=250)
def equal():
    n1=e.get()
    e.delete(0,'end')
    if math=="addition":
        e.insert(0, i+i)
    elif math=="subtraction":
        e.insert(0, i-int(n1))
    elif math=="multiplication":
        e.insert(0, i*int(n1))
    elif math=="division":
        e.insert(0, i/int(n1))

b = ttk.Button(text="=",width=12,command=equal)
b.place(x=150,y=250)

def clear():
    e.delete(0,'end')
b = ttk.Button(text="Clear",width=12,command=clear)
b.place(x=10,y=300)



window.mainloop()
