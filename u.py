import tkinter as tk

def calc():
    try:
        p = float(e1.get()) * float(e2.get())
        r.config(text=f"Product: {p}")
    except:
        r.config(text="Enter valid numbers!")

root = tk.Tk()
root.title("Product App")

tk.Label(root, text="Num 1").grid(row=0, column=0)
tk.Label(root, text="Num 2").grid(row=1, column=0)

e1 = tk.Entry(root); e2 = tk.Entry(root)
e1.grid(row=0, column=1); e2.grid(row=1, column=1)

tk.Button(root, text="Multiply", command=calc).grid(row=2, column=0, columnspan=2)

r = tk.Label(root, text="")
r.grid(row=3, column=0, columnspan=2)

root.mainloop()