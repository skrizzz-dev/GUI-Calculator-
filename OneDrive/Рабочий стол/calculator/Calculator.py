""" Функциональный GUI калькулятор на python """

# Включаем библиотеки
import tkinter as tk
from tkinter import messagebox
from simpleeval import simple_eval

# цвета интерфейса
ENTRY_COLOR = '#0A0909'
BG_COLOR = '#2C2C2C'
BTN_COLOR = '#2C2C2C'
TEXT_COLOR = '#FFFFFF'
CBTN = '#F30000'
OBTN = '#4caf50'
EBTN = '#ff9800'


""" Основные функции калькулятора """

# функция добавление числа и точки
def add_digit(digit):
    if digit.isdigit() or digit == ".":
        value = calc.get()
        if not value:
            return

        if value == "0" and digit == ".":
            calc.delete(0, tk.END)
            calc.insert(0, "0.")

        if value[0] == "0" and len(value) == 1 and digit != ".":
            value = value[1:]

        calc.delete(0, tk.END)
        calc.insert(0, value + digit)

# функция добавления операции (+-*/)
def add_operation(operation):
    value = calc.get()
    if not value:
        return
    if value[-1] in "-+/*":
        value = value[:-1]
    elif "+" in value or "-" in value or "/" in value or "*" in value:
        calculate()
        value = calc.get()
    calc.delete(0, tk.END)
    calc.insert(0, value + operation)
    
# функция расчета
def calculate():
    value = calc.get()
    if not value:
        return
    if value[-1] in "+-/*":
        value = value[:-1]
    calc.delete(0, tk.END)
    try:
        expression = value.replace("×", "*").replace("÷", "/")
        result = simple_eval(expression)
        calc.insert(0, str(result))
    except ZeroDivisionError:
        messagebox.showinfo("Ошибка", "Деление на ноль невозможно!")
    except (NameError, SyntaxError):
        messagebox.showinfo("Внимание", "Нужно только цифры! Вы ввели другие символи")
        calc.insert(0, "0")
    except Exception as e:
        messagebox.showinfo("Ошибка", f"Некорректное выражение: {str(e)}")
        calc.insert(0, "0")

# функция для очистки кальулятора (C)
def clear():
    calc.delete(0, tk.END)
    calc.insert(0, "0")
    
# функция для удаления последнего символа (Backspace)
def delete_last_char():
    value = calc.get()
    if not value:
        return
    if value:
        new_value = value[:-1]
        if new_value == "":
            new_value = "0"
        calc.delete(0, tk.END)
        calc.insert(0, new_value)
        
# функция для возведения число в квадрат 
def raise_to_power():
    value = calc.get()
    if not value:
        return
    try:
        num_value = int(value)
        result = num_value ** 2
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        calc.delete(0, tk.END)
        calc.insert(0, str(result))
    except ValueError:
        messagebox.showinfo("Ошибка", "Невозможно возвести в степень: неверный формат числа")
        calc.delete(0, tk.END)
        calc.insert(0, "0")

# функция для смены знака числа +/-
def add_sign():
    value = calc.get()

    if value == "0":
        return

    elif value.startswith("-"):
        value = value[1:]

    else:
        value = "-" + value

    calc.delete(0, tk.END)
    calc.insert(0, value)

""" Функции для создания кнопок """

# кнопки чисел
def make_digit_button(digit):
    return tk.Button(text=digit, font=('Arial', 13), bd=5, bg=BTN_COLOR, fg=TEXT_COLOR, command=lambda: add_digit(digit))

# кнопка точки
def make_dot_button():
    return  tk.Button(text=".", font=('Arial', 13), bd=5, bg=BTN_COLOR, fg=TEXT_COLOR, command=lambda: add_digit("."))

# кнопки операций
def make_operation_button(operation):
    return tk.Button(text=operation, font=('Arial', 13), bd=5, bg=OBTN, fg=TEXT_COLOR, command=lambda: add_operation(operation))

# кнопка равно (=)
def make_calc_button():
    return tk.Button(text="=", font=('Arial', 13), bd=5, bg=EBTN, fg=TEXT_COLOR, command=calculate)

# кнопка очистки (C)
def make_clear_button():
    return tk.Button(text="C", font=('Arial', 13), bd=5, bg=CBTN, fg=TEXT_COLOR, command=clear)
      
# кнопка удаления последнего символа
def make_delete_button():
    return tk.Button(text="⌫", font=('Arial', 13), bd=5, bg=BTN_COLOR, fg=TEXT_COLOR, command=delete_last_char)
  
# кнопка возведения в квадрат
def make_power_button():
    return tk.Button(text="x²", font=('Arial', 13), bd=5, bg=BTN_COLOR, fg=TEXT_COLOR, command=raise_to_power)

# кнопка смены знака
def make_sign_button():
    return tk.Button(text="+/-", font=("Arial", 13), bd=5, bg=BTN_COLOR, fg=TEXT_COLOR, command=add_sign)


""" Обработка нажатий клавиш """

def press_key(event):
    char = event.char
    keysym = event.keysym

    if  char and (char.isdigit() or char == "."):
        add_digit(char)
        return "break"
    
    if char in "+-*/":
        add_operation(char)
        return "break"

    if keysym == "Return":
        calculate()
        return "break"

    elif keysym == "BackSpace":
        delete_last_char()
        return "break"

    elif keysym == "Return":
        calculate()
        return "break"

    elif (char and char.lower() == "c") or keysym == "Escape":
        clear()
        return "break"

    return "break"

""" Создание интерфейса """

# создание окна
win = tk.Tk()
win.geometry(f"240x360+100+200")
win["bg"] = BG_COLOR
win.title('Калькулятор')
win.resizable(False, False)

# создание поле ввода
calc = tk.Entry(win, justify=tk.RIGHT, font=('Arial', 20), bg=ENTRY_COLOR, fg=TEXT_COLOR, width=1)
calc.insert(0, "0")
calc.grid(row=0, column=0, columnspan=4, sticky='we', padx=5, pady=5, ipady=5)
calc.focus_set()
calc.bind("<Key>", press_key)

# создание кнопок цифр и размешение
make_digit_button('1').grid(row=2, column=0, sticky='wens', padx=5, pady=5)
make_digit_button('2').grid(row=2, column=1, sticky='wens', padx=5, pady=5)
make_digit_button('3').grid(row=2, column=2, sticky='wens', padx=5, pady=5)
make_digit_button('4').grid(row=3, column=0, sticky='wens', padx=5, pady=5)
make_digit_button('5').grid(row=3, column=1, sticky='wens', padx=5, pady=5)
make_digit_button('6').grid(row=3, column=2, sticky='wens', padx=5, pady=5)
make_digit_button('7').grid(row=4, column=0, sticky='wens', padx=5, pady=5)
make_digit_button('8').grid(row=4, column=1, sticky='wens', padx=5, pady=5)
make_digit_button('9').grid(row=4, column=2, sticky='wens', padx=5, pady=5)
make_digit_button('0').grid(row=5, column=1, sticky='wens', padx=5, pady=5)

# создание кнопок операций и размешение
make_operation_button("÷").grid(row=1, column=3, sticky='wens', padx=5, pady=5)
make_operation_button("×").grid(row=2, column=3, sticky='wens', padx=5, pady=5)
make_operation_button("-").grid(row=3, column=3, sticky='wens', padx=5, pady=5)
make_operation_button("+").grid(row=4, column=3, sticky='wens', padx=5, pady=5)

# создание дополнительных операций и размешение
make_calc_button().grid(row=5, column=3, sticky='wens', padx=5, pady=5)
make_clear_button().grid(row=1, column=0, sticky='wens', padx=5, pady=5)
make_dot_button().grid(row=5, column=2, sticky='wens', padx=5, pady=5)
make_sign_button().grid(row=5, column=0, sticky='wens', padx=5, pady=5)
make_delete_button().grid(row=1, column=2, sticky='wens', padx=5, pady=5)
make_power_button().grid(row=1, column=1, sticky='wens', padx=5, pady=5)

""" настройка сетки """

# устанавливает минимальную ширину колонок (в пикселях)
win.grid_columnconfigure(0, minsize=60)
win.grid_columnconfigure(1, minsize=60)
win.grid_columnconfigure(2, minsize=60)
win.grid_columnconfigure(3, minsize=60)

# устанавливает минимальную высоту строк (в пикселях)
win.grid_rowconfigure(1, minsize=60)
win.grid_rowconfigure(2, minsize=60)
win.grid_rowconfigure(3, minsize=60)
win.grid_rowconfigure(4, minsize=60)
win.grid_rowconfigure(5, minsize=60)

# запуск программы
if __name__ == "__main__":
    win.mainloop()
