import tkinter as tk

def press(key):
    entry.insert(tk.END, key)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

root = tk.Tk()
root.title("Modern Calculator")
root.configure(bg="#2E2E2E")

entry = tk.Entry(root, width=20, font=('Arial', 20), borderwidth=0, relief="flat", bg="#3C3F41", fg="white", insertbackground="white")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=20, ipady=10)

buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

row_val = 1
col_val = 0

for button in buttons:
    action = lambda x=button: press(x) if x != "=" else calculate()
    b = tk.Button(root, text=button, width=5, height=2, font=('Arial', 16, 'bold'),
                  command=action, bg="#4E4E4E", fg="white", activebackground="#6E6E6E", activeforeground="white", border=0)
    b.grid(row=row_val, column=col_val, padx=5, pady=5, ipadx=5, ipady=5)
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1

clear_button = tk.Button(root, text="C", width=22, height=2, font=('Arial', 16, 'bold'),
                         command=clear, bg="#D35400", fg="white", activebackground="#E67E22", activeforeground="white", border=0)
clear_button.grid(row=row_val, column=0, columnspan=4, padx=5, pady=10)

root.mainloop()
