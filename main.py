from tkinter import*
#from math import sqrt
from question import question3_generation, question2_generation, question1_generation
from tkinter import messagebox

parameter1 = ""
parameter2 = ""
parameter3 = 1
window = Tk()
window.title("Генератор задач")
window.geometry("300x460")
window.resizable(False, False)


# выбор режима
# уравнение - 1, выражение - 2, упростить - 3
def add_parameter(x):
    global parameter1
    if x == 1:
        button1.config(bg='green', text='✓')
        button2.config(bg='red', text='✕')
        button3.config(bg='red', text='✕')
        parameter1 = x
    elif x == 2:
        button2.config(bg='green', text='✓')
        button1.config(bg='red', text='✕')
        button3.config(bg='red', text='✕')
        parameter1 = x
    elif x == 3:
        button3.config(bg='green', text='✓')
        button2.config(bg='red', text='✕')
        button1.config(bg='red', text='✕')
        parameter1 = x

#Выбор чисел
# однозначные - 1, 2-х значные - 2, 3-х значные - 3, 4-х значные - 4 
def add_parameter2(x):
    global parameter2
    if x == 1:
        button4.config(bg='green', text='✓')
        button5.config(bg='red', text='✕')
        button6.config(bg='red', text='✕')
        button7.config(bg='red', text='✕')
        parameter2 = x
    elif x == 2:
        button5.config(bg='green', text='✓')
        button4.config(bg='red', text='✕')
        button6.config(bg='red', text='✕')
        button7.config(bg='red', text='✕')
        parameter2 = x
    elif x == 3:
        button6.config(bg='green', text='✓')
        button5.config(bg='red', text='✕')
        button4.config(bg='red', text='✕')
        button7.config(bg='red', text='✕')
        parameter2 = x
    elif x == 4:
        button7.config(bg='green', text='✓')
        button4.config(bg='red', text='✕')
        button5.config(bg='red', text='✕')
        button6.config(bg='red', text='✕')
        parameter2 = x

#Выбор кол-ва заданий
def add_parameter3(x):
    global parameter3
    parameter3 = exercise_quantity_scale.get()

#Распределение
def start_generation():
    global result
    if parameter1 == 1:
        result = question1_generation(parameter2, parameter3)
        open_window()
    elif parameter1 == 2:
        result = question2_generation(parameter2, parameter3)
        open_window()
    elif parameter1 == 3:
        result = question3_generation(parameter2, parameter3)
        open_window()
    else:
        messagebox.showerror("Ошибка", "Выберите один из параметров в первом и втором пункте\n(Количество по умолчанию 1)")

#Открываем окно с задачами
def open_window():
    window2 = Toplevel(window)
    window2.title("")
    window2.geometry("350x450")
    window2.resizable(False, False)

    entry = Text(window2, width=60, height=20, font='Arial 10')
    entry.pack()
    entry.insert(0.0, result)


#кнопки выбор режима
pretty_frame = LabelFrame(text = "Выбор задания")
pretty_frame.grid(row=0, column=0, padx=10, pady=5)
button1 = Button(pretty_frame, text='✕', bg='red', width=3, command=lambda: add_parameter(1))
button1.grid(row=1, column=0, padx=20, pady=5)
label1 = Label(pretty_frame, text='              уравнение   ', font='Arial 10 bold')
label1.grid(row=1, column=1, padx=20, pady=5)
button2 = Button(pretty_frame, text='✕', bg='red', width=3, command=lambda: add_parameter(2))
button2.grid(row=2, column=0, padx=20, pady=5)
label2 = Label(pretty_frame, text='              выражение   ', font='Arial 10 bold')
label2.grid(row=2, column=1, padx=20, pady=5)
button3 = Button(pretty_frame, text='✕', bg='red', width=3, command=lambda: add_parameter(3))
button3.grid(row=3, column=0, padx=20, pady=5)
label3 = Label(pretty_frame, text='              многочлены   ', font='Arial 10 bold')
label3.grid(row=3, column=1, padx=20, pady=5)


#Кнопки выбор чисел
pretty_frame2 = LabelFrame(text = "Выбор размера чисел")
pretty_frame2.grid(row=1, column=0, padx=10, pady=10)
button4 = Button(pretty_frame2, text='✕', bg='red', width=3, command=lambda: add_parameter2(1))
button4.grid(row=1, column=0, padx=20, pady=5)
label4 = Label(pretty_frame2, text='    Однозначные числа  ', font='Arial 10 bold')
label4.grid(row=1, column=1, padx=20, pady=5)
button5 = Button(pretty_frame2, text='✕', bg='red', width=3, command=lambda: add_parameter2(2))
button5.grid(row=2, column=0, padx=20, pady=5)
label5 = Label(pretty_frame2, text='     2-х значные числа   ', font='Arial 10 bold')
label5.grid(row=2, column=1, padx=20, pady=5)
button6 = Button(pretty_frame2, text='✕', bg='red', width=3, command=lambda: add_parameter2(3))
button6.grid(row=3, column=0, padx=20, pady=5)
label6 = Label(pretty_frame2, text='     3-х значные числа   ', font='Arial 10 bold')
label6.grid(row=3, column=1, padx=20, pady=5)
button7 = Button(pretty_frame2, text='✕', bg='red', width=3, command=lambda: add_parameter2(4))
button7.grid(row=4, column=0, padx=20, pady=5)
label7 = Label(pretty_frame2, text='     4-х значные числа   ', font='Arial 10 bold')
label7.grid(row=4, column=1, padx=20, pady=5)

#Шкала кол-ва заданий
pretty_frame3 = LabelFrame(text='Количество заданий')
pretty_frame3.grid(row=2, column=0)
exercise_quantity_scale = Scale(pretty_frame3, from_=1, to=10, orient=HORIZONTAL, width=20, length=200, 
    activebackground='green', fg="black", command=add_parameter3)
exercise_quantity_scale.grid(row=0, column=0, padx=34, pady=10)

send_request_button = Button(text = 'Сгенерировать задания', command=start_generation)
send_request_button.grid(row=3, column=0, pady=10)



window.mainloop()