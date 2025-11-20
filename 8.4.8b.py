from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Radio Button Demo")
v = IntVar()
v.set(1)  

Label(root, text="Chọn số:", font=("Arial", 12)).pack(pady=10)

Radiobutton(root, text="1", variable=v, value=1).pack()
Radiobutton(root, text="2", variable=v, value=2).pack()
Radiobutton(root, text="3", variable=v, value=3).pack()

def show_choice():
    messagebox.showinfo("Kết quả", f"Bạn chọn số: {v.get()}")

Button(root, text="Click Me", command=show_choice).pack(pady=15)

root.mainloop()
