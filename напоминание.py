from tkinter import *
from tkinter import messagebox as mb
from tkinter simpledialog as sd
import datetime
import time
import pygame as pg
pg.init()
pg.mixer.music.load('music.mp3')

window = Tk()
window.title('Напоминание')
label = Label(text='Установите напоминание')
label.pack(pady=10)
set_button = Button(text='Установить напоминание', command=set)
set_button.pack(0)

window.mainloop()
