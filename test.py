import tkinter as tk

PINK = "#FFD1DC"
DARK_PINK = "#FFB6C1"
WHITE = "#FFF0F5"
TEXT = "#D46A92"

root = tk.Tk()
root.title("Coquette Calculator")
root.geometry("320x400")
root.config(bg=PINK)

entry = tk.Entry(root, font=("Comic Sans MS", 24), bg=WHITE, fg=TEXT, bd=0, justify="right")
entry.pack(pady=20, padx=15, ipady=15, fill="x")

def click(btn):
    entry.insert(tk.END, btn)
def clear():
    entry.delete(0, tk.END)
def equal():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

buttons = [
    ['C', '(', ')', '/'],
    ['7', '8', '9', '*'],
    ['4', '5', '6', '-'],
    ['1', '2', '3', '+'],
    ['0', '.', '=']
]

for row in buttons:
    frame = tk.Frame(root, bg=PINK)
    frame.pack(expand=True, fill="both")
    for btn in row:
        if btn == 'C': cmd = clear
        elif btn == '=': cmd = equal
        else: cmd = lambda x=btn: click(x)
            
        tk.Button(frame, text=btn, font=("Comic Sans MS", 16, "bold"), 
              bg=WHITE, fg=TEXT, bd=0, command=cmd).pack(side="left", expand=True, fill="both", padx=2, pady=2)

root.mainloop()