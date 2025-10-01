from tkinter import *
from tkinter import  filedialog as fd
import os
import shutil
from datetime import datetime
from tkinter import messagebox as mb

def choose_dir():
    direct = fd.askdirectory()
    if direct:
        organize_photos(direct)


def organize_photos(directory):
    for file in os.listdir(directory): #Выбираем файл из папки
        if file.lower().endswith(('.jpd','.pbg','.jpeg')):
            filepath = os.path.join(directory,file) # Запоминаем путь к этому файлу
            timestamp = os.path.getmtime(filepath) # Запоминаем временную метку в миллиардах сек
            date = datetime.fromtimestamp(timestamp) # Преобразуем в нормальную дату
            year_month = date.strftime('%Y_%m') #Норм дату преобразуем в месяц и год
            new_dir = os.path.join(directory,year_month) # Создаем имя новой папки
            if not os.path.exists(new_dir):
                os.makedirs(new_dir)
            shutil.move(filepath, os.path.join(new_dir,file)) #В новую папку отправляет файл
    mb.showinfo('Готово! Все фотографии рассортированы!')

window = Tk()
window.withdraw()

choose_dir()

window.mainloop()