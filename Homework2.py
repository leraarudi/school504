from tkinter import *
from tkinter import messagebox

def inputname():
    name = entry_name.get()
    messagebox.showinfo(f"Имя", f"Вы ввели имя: {name}")


def inputsurname():
    surname= entry_surname.get()
    messagebox.showinfo(f"Фамилия", f"Вы ввели фамилию: {surname}")


def inputotchestvo():
    otch = entry_otch.get()
    messagebox.showinfo(f"Отчество", f"Вы ввели отчество: {otch}")

root = Tk()
root.title("Ввод ФИО")
root.geometry('600x400+450+300')

text = Label(root, text = 'Введите имя: ')
text.config(font = 'Arial 15')
text.pack(pady=10)

entry_name = Entry(width=10, font= 'Arial 18', justify= 'center')
entry_name.pack()

btn = Button (root)
btn.config(width = 3, font = 'Arial 15', text = 'ок', command=inputname)
btn.pack(pady=5)

text1 = Label(root, text = 'Введите фамилию: ')
text1.config(font = 'Arial 15')
text1.pack(pady=10)

entry_surname = Entry(width=10, font = 'Arial 18', justify= 'center')
entry_surname.pack()

btn1 = Button (root)
btn1.config(width = 3, font = 'Arial 15', text = 'ок',command= inputsurname)
btn1.pack(pady=5)

text2 = Label(root, text = 'Введите отчество: ')
text2.config(font = 'Arial 15')
text2.pack(pady=10)

entry_otch = Entry(width=10, font = 'Arial 18', justify= 'center')
entry_otch.pack()

btn2 = Button (root)
btn2.config(width = 3, font = 'Arial 15', text = 'ок', command=inputotchestvo)
btn2.pack(pady=5)



root.mainloop()