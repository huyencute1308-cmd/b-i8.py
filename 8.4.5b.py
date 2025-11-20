import tkinter as tk

root = tk.Tk()
root.title("Indicator Button Example")

v = tk.IntVar()
v.set(1)

languages = [
    ("Python", 1),
    ("Perl", 2),
    ("Java", 3),
    ("C++", 4),
    ("C", 5)
]

def ShowChoice():
    print("Bạn chọn:", v.get())

tk.Label(root,
         text="Choose your favourite programming language:",
         padx=20).pack()

for language, val in languages:
    tk.Radiobutton(root,
                   text=language,
                   variable=v,
                   value=val,
                   command=ShowChoice,
                   indicatoron=0,       
                   width=20,
                   pady=5).pack(anchor=tk.W, padx=10, pady=3)

root.mainloop()
