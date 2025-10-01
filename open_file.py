# file = open('text.txt','r',encoding='utf-8')
# s = file.readline() #отображение строки,читает по построчно
# print(s)
# # s = file.read() #полный текст файла
# # print(s)
# ls = file.readlines() #получаем список - каждый элемент списка одна строка
# print(s)
# file.close() #обязательно нужно закрывать файлы

# for i in open('text.txt','r',encoding='utf-8'):
#     print(i.strip()) #метод ридлайн

with open('text.txt','r',encoding='utf-8') as f:
#     ls = fl.read().title().split()
# ls.sort()
# print(ls)
#
with open('text1.txt','a',encoding='utf-8') as file:
    for k,i in enumerate(ls,1): #нумерует каждый элемент списка ls
        file.write(f'{k}.{i}\n')
    # ls = fl.readlines()
print(ls)
# for i in ls:
#     word = i.split()
#     for j in word:
#         print(j)

# for ls in file:
#     ls_lower = ls.lower()
#     if 'nec' in ls_lower:
#         count_nec += 1
#     if 'sharp' in ls_lower:
#         count_sharp += 1
#     if 'sony' in ls_lower:
#         count_sony += 1
#
# print(f"Количество строк с NEC: {count_nec}")
# print(f"Количество строк с SHARP: {count_sharp}")
# print(f"Количество строк с SONY: {count_sony}")