import tkinter as tk

expression = ""

def press(num):
    """
    Appends the number/operator to the expression and updates the display.
    """
    global expression
    expression += str(num)
    equation.set(expression)

def equals():
    """
    Evaluates the expression and displays the result.
    """
    global expression
    try:
        total = str(eval(expression))
        equation.set(total)
        expression = total
    except ZeroDivisionError:
        equation.set("Error: Div by 0")
        expression = ""
    except Exception:
        equation.set("Error")
        expression = ""

def clear():
    """
    Clears the expression and the display.
    """
    global expression
    expression = ""
    equation.set("")

if __name__ == "__main__":
    
    gui = tk.Tk()
    gui.title("Calculator")
    gui.geometry("280x300")
    gui.resizable(False, False)

    
    equation = tk.StringVar()
    expression_field = tk.Entry(gui, textvariable=equation, font=('Arial', 20), bd=10, insertwidth=4, width=14, justify='right')
    expression_field.grid(columnspan=4)

    
    button1 = tk.Button(gui, text=' 1 ', fg='black', bg='light gray', command=lambda: press(1), height=2, width=7)
    button1.grid(row=2, column=0)

    button2 = tk.Button(gui, text=' 2 ', fg='black', bg='light gray', command=lambda: press(2), height=2, width=7)
    button2.grid(row=2, column=1)

    button3 = tk.Button(gui, text=' 3 ', fg='black', bg='light gray', command=lambda: press(3), height=2, width=7)
    button3.grid(row=2, column=2)

    button_plus = tk.Button(gui, text=' + ', fg='black', bg='light gray', command=lambda: press('+'), height=2, width=7)
    button_plus.grid(row=2, column=3)

    button4 = tk.Button(gui, text=' 4 ', fg='black', bg='light gray', command=lambda: press(4), height=2, width=7)
    button4.grid(row=3, column=0)

    button5 = tk.Button(gui, text=' 5 ', fg='black', bg='light gray', command=lambda: press(5), height=2, width=7)
    button5.grid(row=3, column=1)

    button6 = tk.Button(gui, text=' 6 ', fg='black', bg='light gray', command=lambda: press(6), height=2, width=7)
    button6.grid(row=3, column=2)

    button_minus = tk.Button(gui, text=' - ', fg='black', bg='light gray', command=lambda: press('-'), height=2, width=7)
    button_minus.grid(row=3, column=3)

    button7 = tk.Button(gui, text=' 7 ', fg='black', bg='light gray', command=lambda: press(7), height=2, width=7)
    button7.grid(row=4, column=0)

    button8 = tk.Button(gui, text=' 8 ', fg='black', bg='light gray', command=lambda: press(8), height=2, width=7)
    button8.grid(row=4, column=1)

    button9 = tk.Button(gui, text=' 9 ', fg='black', bg='light gray', command=lambda: press(9), height=2, width=7)
    button9.grid(row=4, column=2)

    button_multiply = tk.Button(gui, text=' * ', fg='black', bg='light gray', command=lambda: press('*'), height=2, width=7)
    button_multiply.grid(row=4, column=3)

    button0 = tk.Button(gui, text=' 0 ', fg='black', bg='light gray', command=lambda: press(0), height=2, width=7)
    button0.grid(row=5, column=0)

    button_dot = tk.Button(gui, text=' . ', fg='black', bg='light gray', command=lambda: press('.'), height=2, width=7)
    button_dot.grid(row=5, column=1)

    button_equals = tk.Button(gui, text=' = ', fg='black', bg='gray', command=equals, height=2, width=7)
    button_equals.grid(row=5, column=2)

    button_divide = tk.Button(gui, text=' / ', fg='black', bg='light gray', command=lambda: press('/'), height=2, width=7)
    button_divide.grid(row=5, column=3)

    button_clear = tk.Button(gui, text='Clear', fg='black', bg='blue', command=clear, height=2, width=33)
    button_clear.grid(row=6, column=0, columnspan=4)

    
    gui.mainloop()