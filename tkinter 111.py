from tkinter import *

def result():
    answ = int(n.get().strip())
    answ1 = int(n1.get().strip())
    res = answ + answ1
    answer.config(text=res)

WIDTH = 1920
HEIGHT = 1080
WIDTH_R = 500
HEIGHT_R = 250
root = Tk()
root.geometry('450x250+400+200')
# root.geometry(f'{WIDTH_R}x{HEIGHT_R}+'
#               f'{WIDTH//2 - WIDTH_R//2}+{HEIGHT//2 - HEIGHT_R//2 - 25}')
text = Label(root, text = 'Введите значение: ')
text.config(font = 'Arial 20', bg = 'grey', fg = '#ffff00')
text.pack(pady=10)
n = Entry(width=5, font= 'Arial 20', justify= 'center')
n.pack()

btn = Button (root)
btn.config(width = 1, font = 'Arial 20', text = '+', command = result)
btn.pack()

n1 = Entry(width=5, font= 'Arial 20', justify= 'center')
n1.pack(pady=5)
answer = Label(root, text = '  ')
answer.config(font = 'Arial 20', bg = 'grey', fg = '#ffff00')
answer.pack(pady=10)

# n1.bind ('<Return>',result)

root.mainloop()