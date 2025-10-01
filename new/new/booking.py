# def book_seat(seats):
#     seat_name = input ('Введите место для бронирования (от Б1 до Б9): ')
#     try:
#         i = seats.index([seat_name,'свободно'])
#         seats[i][1] = (seat_name,'забронировано')
#         print(f'Место {seat_name} успешно забронировано.')
#     except ValueError:
#         print(f'Место {seat_name} уже забронировано или не существует.')
#     except Exception as e:
#         print(f' Произошла неожиданная ошибка : {e}')
# seats = {f'Б{i}':'свободно' for i in range (1,10)}
# print(seats)
# while True:
#     book_seat(seats)
#     booking = input('Хотите забронировать еще одно место? (Да/Нет): ')
#     if booking.lower() != 'да':
#         break
# print('Итоговое состояние бронирования мест')
# for seat in seats:
#     print(f'{seat[0]}: {seat[1]}')
import json
#     with open('C:\\Users\\Valeria\\Downloads\\Demo.log', 'w',encoding='utf-8') as file:
    #
    #
    # #     for k, i in enumerate(ls, 1): # нумерует каждый элемент списка ls
    # #         file.write(f'{k}.{i}\n')
    # # for i in ls:
    # #     word = i.split(r'[\n]')
    # #     for j in word:
    # #         print(j)
    #
    #         for ls in file:
    #             ls_lower = ls.lower()
    #             if 'nec' in ls_lower:
    #                 count_nec += 1
    #             if 'sharp' in ls_lower:
    #                 count_sharp += 1
    #             if 'sony' in ls_lower:
    #                 count_sony += 1
    #
    # print(f"Количество строк с NEC: {count_nec}")
    # print(f"Количество строк с SHARP: {count_sharp}")
    # print(f"Количество строк с SONY: {count_sony}")

# from  tkinter import *
# from  tkinter import messagebox as mb
# # from tkinter.messagebox import showinfo
# #
# # from pygame.display import update
#
# def book_seat(event=None):
#     s = seat_entry.get()
#     try:
#         if seats[s] =='свободно':
#             seats[s] = 'забронировано'
#             update_canvas()
#             mb.showinfo('Успех', f'Место {s} успешно забронировано.')
#         else:
#             mb.showinfo('Ошибка!', f'Место {s} уже забронировано или не существует.')
#     except KeyError:
#         mb.showinfo('Ошибка', f'Место {s} не существует.')
# def update_canvas():
#     # canvas.delete('all')
#     for i,(seat,status) in enumerate(seats.items()):
#         x = i*40+20
#         y = 20
#         color = 'green' if status == ('свободно') else 'red'
#         canvas.create_rectangle(x,y,x+30,y+30, fill=color)
#         canvas.create_text(x+15,y+15,text=seat)
#
# def cancel_booking(event=None):
#     s = cancel_seat_entry.get()
#     try:
#         if seats[s] =='забронировано':
#             seats[s] = 'свободно'
#             update_canvas()
#             mb.showinfo('Успех', f'Бронь Места {s} успешно отменена.')
#         else:
#             mb.showinfo('Ошибка!', f'Место {s} не забронировано или не существует.')
#     except KeyError:
#         mb.showinfo('Ошибка', f'Место {s} не существует.')
#
#
#
# window = Tk()
# window.title('Бронирование мест')
# window.geometry('400x300')
#
# canvas = Canvas(width=400, height=110)
# canvas.pack(pady=10)
# seats = {f'Б{i}':'свободно' for i in range (1,10)}
# update_canvas()
# seat_entry = Entry()
# seat_entry.pack(pady=10)
# seat_entry.focus()
# seat_entry.bind('<Return>',book_seat)
#
# x = 10
# y = 80
# color = 'green'
# canvas.create_rectangle(x,y,x+30,y+30, fill=color)
# canvas.create_text(x+80,y+15,text='Свободно')
#
# x = 150
# y = 80
# color = 'red'
# canvas.create_rectangle(x,y,x+30,y+30, fill=color)
# canvas.create_text(x+100,y+15,text='Забронировано')
#
# Button(text='Забронированить место', command=book_seat).pack(pady=10)
#
# cancel_seat_entry = Entry()
# cancel_seat_entry.pack(pady=10)
# cancel_seat_entry.bind('<Return>',cancel_booking)
#
# Button(text='Отменить бронь', command=cancel_booking).pack(pady=10)
#
#
# window.mainloop()


from tkinter import *
import json

seats = {str(i):'free' for i in range(1,10)}
with open ('../../seats.json', 'r') as fl:
    # json.dump(seats,fl)
    seats = json.load(fl)
# print(seats)



def handler1(event,key):
    if seats.get(str(key)) == 'busy':
        seats[str(key)]='free'
        btns[(key)-1].config(bg='lightgrey')
        with open('../../seats.json', 'w') as fl:
            json.dump(seats, fl)

def handler(key):
    if seats.get(str(key)) == 'free':
        seats[str(key)]='busy'
        btns[(key)-1].config(bg='yellow')
        with open('../../seats.json', 'w') as fl:
            json.dump(seats, fl)

root = Tk()
root.geometry('300x450')
frame = Frame(root)
frame.grid(pady=10)

# btn1 = Button(frame)
# btn1.config(width=3, font = 'Arial 20', text ='1',
#             bg='lightgrey' if seats['1'] == 'free' else 'yellow',
#             command=lambda : handler('1'))
# btn1.grid(row=0,column=0)
#
# btn2 = Button(frame)
# btn2.config(width=3, font = 'Arial 20', text ='2',
#             bg='lightgrey' if seats['2'] == 'free' else 'yellow',
#             command=lambda : handler('2'))
# btn2.grid(row=0,column=1)
#
# btn3 = Button(frame)
# btn3.config(width=3, font = 'Arial 20', text ='3',
#            bg = 'lightgrey' if seats ['3'] == 'free' else 'yellow',
#                                 command=lambda : handler(')3'))
# btn3.grid(row=0,column=2)
btns = []
for i in range (3):
    for j in range(3):
        num = i*3 + j +1
        btn = Button(frame)
        btn.config(width=3, font = 'Arial 20', text =num,
                                        command=lambda n=num : handler('n'))
        btn.grid(row=i,column=j)
        btn.bind('<Button-3>',lambda event, n=num: handler1(event,n))
        btns.append(btn)

for k,v in seats.items():
    print(seats)
    if v == 'busy':
        btns[int(k)-1].config(bg = 'yellow')
    else:
        btns[int(k) - 1].config(bg='lightgrey')

root.mainloop()
