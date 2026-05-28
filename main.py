from tkinter import *
import decimals

def clear():
    binary_variable.set("")
    octal_variable.set("")
    hexadecimal_variable.set("")

def submit():
    try:
        n = int(dec_entry.get())
    except ValueError as e:
        error_variable.set("You did not enter a number!")
        clear()
    else:
        if n > 0:
            binary_variable.set(f"Binary: {decimals.dec_to_binary(n)}")
            octal_variable.set(f"Octal: {decimals.dec_to_oct(n)}")
            hexadecimal_variable.set(f"Hexadecimal: {decimals.dec_to_hex(n)}")
            error_variable.set("")
        else:
            error_variable.set("You entered negative a number!")
            clear()



window = Tk()
window.geometry("420x420")

dec_label = Label(window, text="Insert decimal number:", font=('Arial', 15))
dec_label.pack()
dec_entry = Entry(window, font=('Arial', 15, 'bold'))
dec_entry.pack()

submit_button = Button(window, text="Submit", command=submit)
submit_button.pack()

binary_variable = StringVar()
binary_variable.set("")
binary_label = Label(window, textvariable=binary_variable, font=('Arial', 15))
binary_label.pack()

octal_variable = StringVar()
octal_variable.set("")
octal_label = Label(window, textvariable=octal_variable, font=('Arial', 15))
octal_label.pack()

hexadecimal_variable = StringVar()
hexadecimal_variable.set("")
hexadecimal_label = Label(window, textvariable=hexadecimal_variable, font=('Arial', 15))
hexadecimal_label.pack()

error_variable = StringVar()
error_variable.set("")
error_label = Label(window, textvariable=error_variable, font=('Arial', 15))
error_label.pack()

window.mainloop()