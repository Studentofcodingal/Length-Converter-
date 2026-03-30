from tkinter import *

window = Tk()
window.title("Length Converter (inches - cm)")
window.geometry("400x200")

Inches_Label = Label(text="Inches",bg="#3895D3", fg="black", width=18)

Inches_entry = Entry()

def calculate():
    Inches = int(Inches_entry.get())
    Centimeter = Inches * 2.54
    message = f"{Inches} inches = {Centimeter} cm"
    textbox.delete(1.0, END)
    textbox.insert(END, message)

textbox = Text(bg="#BEBEBE", fg="black")

button = Button(text="Calculate", command=calculate, bg="red", fg="black")

Inches_Label.place(x=20, y=30)

Inches_entry.place(x=180, y=30)

button.place(x=150, y=70)

textbox.place(y=120)

window.mainloop()