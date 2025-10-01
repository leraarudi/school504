from tkinter import *
from tkinter import messagebox as mb

def summ():
    s1 = e1.get()
    if not s1.lstrip('-').isdigit():
        mb.showerror(
            'Ошибка!',
                     'В первое поле должно быть введено целое число')
        return

    s2 = e2.get()
    if not s2.lstrip('-').isdigit():
        mb.showerror(
            'Ошибка!',
                     'В второе поле должно быть введено целое число')
        return

    s3 = e3.get()
    if not s3.lstrip('-').isdigit():
        mb.showerror(
            'Ошибка!',
            'В третье поле должно быть введено целое число')
        return

    slag1 = int(s1)
    slag2 = int(s2)
    slag3 = int(s3)
    summa = slag1+slag2+slag3

    p1['text'] = f'{s1} + {s2} + {s3}= {summa}'

    answer = mb.askretrycancel(title='Вопрос', message='Сложить еще числа?')
    if answer:
        e1.delete(0,END)
        e2.delete(0,END)
        e3.delete(0, END)
        p1['text'] = ''
    else:
        window.destroy()

def mult():
    m1 = e1.get()
    if not m1.lstrip('-').isdigit():
        mb.showerror(
            'Ошибка!',
                     'В первое поле должно быть введено целое число')
        return

    m2 = e2.get()
    if not m2.lstrip('-').isdigit():
        mb.showerror(
            'Ошибка!',
                     'В второе поле должно быть введено целое число')
        return

    m3 = e3.get()
    if not m3.lstrip('-').isdigit():
        mb.showerror(
            'Ошибка!',
            'В третье поле должно быть введено целое число')
        return

    mn1 = int(m1)
    mn2 = int(m2)
    mn3 = int(m3)
    mult1 = mn1*mn2*mn3

    p1['text'] = f'{m1} * {m2} * {m3}= {mult1}'

    answer = mb.askretrycancel(title='Вопрос', message='Сложить еще числа?')
    if answer:
        e1.delete(0,END)
        e2.delete(0,END)
        e3.delete(0, END)
        p1['text'] = ''
    else:
        window.destroy()



window = Tk()
window.title('Калькулятор')

m = Label(height=3,text='Введите 3 целых числа и нажмите на кнопку')
m.pack()

e1 = Entry()
e1.pack()

e2 = Entry()
e2.pack()

e3 = Entry()
e3.pack()

b = Button(text='Сложить три числа', command=summ)
b.pack()

b1 = Button(text='Умножить три числа', command=mult)
b1.pack()

p1 = Label(height=3)
p1.pack()

window.mainloop()
