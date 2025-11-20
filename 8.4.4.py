from tkinter import *
window = Tk()
window.title("Welcome to LikeGeeks app")
window.geometry('350x200') 
lbl = Label(window, text="Hello", font=("Arial Bold", 10))
lbl.grid(column=0, row=0, padx=10, pady=10) 

def clicked():
    lbl.configure(text="Button was clicked !!")
    window.configure(bg="lightblue")
    
def handle_key_press(event):
    if event.keysym == 'Return':
        lbl.configure(text="Enter key was pressed!")
        window.configure(bg="lightgreen")
        
btn = Button(
    window, 
    text="Click Me or Press Enter", 
    command=clicked, 
    bg="blue",         
    fg="white"         
)
btn.grid(column=1, row=0, padx=10, pady=10) 

window.bind('<Key-Return>', handle_key_press)

window.mainloop()
