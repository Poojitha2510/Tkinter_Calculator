import tkinter as tk
'''Imports Tkinter module
tk is an alias for easy access'''

#Button click handler
def press(v):
    entry.insert(tk.END,v)
    '''called when a number or operator button is clicked 
    Insert the pressed value at the of  Entry widget'''

def clear():
    entry.delete(0,tk.END)
    '''clears the calculator screen
    Delets all characters from the 0 to End'''

#calcultions Functions
def calc():
    try:
        result = eval(entry.get())
        '''enmtry.get() retrives the expression e.g.(2+6) 
        eval() evaluates the strings as a python expression'''

        entry.delete(0,tk.END) #clears the old expression
        entry.insert(0,result) #Display exception insttead of crashing

    except:
        entry.delete(0,tk.END)
        entry.insert(0,"Invalid expressions")
        '''Handles invalid expression (e.g. 5++)
        Displays "expression" instead of crashing'''

#Main windows creation
root=tk.Tk() #creates the main application window

root.title("CALCULATOR")

root.configure(bg="blue")#disables resizing 0f window

root.resizable(False,False)#disable resizing the window

#entry Widget(Display screen)
entry=tk.Entry(
    root,
    font=("Times new roman",20),
    bg="#2d2d2d",
    fg="white",
    justify="right"
)
'''text input feild 
Acts as the calculator display
Right-aligned for  better calculator look'''

entry.grid(row=0,column=0,columnspan=4,pad=12,ipady=10)


#Button Labels
button=[
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]

#Dynamic Button Creation
r=1
c=0
'''Rows and column counter for grid layout'''

for b in button:
    cmd=calc if b=='=' else lambda x=b:press(x)
    '''if button is "=",call calc()
    else,call press() with the button value
    lambda x=b prevents late binding issue'''

    tk.Button(
        root,
        text=b,
        command=cmd,
        font=("calibri",14),
        width=5,
        height=2,
        b="#ff9500" if b in "+-*/" else "#3a3a3a",
        fg="white",
        bd=0
    ).grid(row=r,column=c,padx=6,pady=6)
    c+=1
    if c==4:
        r+1
        c=0
        '''moves to the next row after 4 buttons'''

#clear Button
tk.Button(
    root,
    text="clear",
    command=clear,
    font=("calibri",14),
    width=22,
    height=2,
    bg="#ff3b3b",
    fg="white",
    bd=0
).grid(row=r,column=0,columnspan=4,pady=6)

#Event Loop

root.mainloop()