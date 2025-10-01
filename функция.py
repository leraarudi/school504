# def summator(x=30,y=10): # Параметры функции
# def summator(*args):
# #     # x = 7
# #     # y = 15
#     print(args)
#     return sum(args)
# # n = summator(10,20) #  позиционный аргументы при вызове функции
# # print(n)
# print(summator(5,7,3,5,6)) # аргументы при вызове функции
# print(summator(15,26)) # аргументы при вызове функции
# print(summator(15))
# print(summator())
# print(summator(y=35))
# def summator():  # Параметры функции
#     x =  input ('jsjhbdkjd')
#     y = input('jdbkfk')
#     # print(x+y)
#     return x+y
#
#
# s = summator()
# print(s)


# def proba (x,y):
#     # x +=1 # локальная переменная
#
#     print('x = ',x,y)
#
#
# x=100 #глобальная переменнная(принадлежит модулю) не можем менять в функции ее значение
# proba(2,77)
# print('Modul X = ',x)


# def proba(z, y):
#     global x
#     x +=50
#
#     print('x = ', x, y)
#
#
# x = 100  # глобальная переменнная(принадлежит модулю) не можем менять в функции ее значение
# proba(2, 77)
# x=300
# proba(2, 77)
# print('Modul X = ', x)

def is_even(n:int)->bool:
    """ docstring."""
    # print(type(n))
    # if n % 2 == 0:
    #     return True
    # else:
    #     return False
    return n % 2 == 0


def choice_even(x, y):
    for i in range(x, y + 1):
        if is_even(i):
            print(i, end=' ')


choice_even(100, 141)
# print(is_even(12))
# # is_even('12')
# print(is_even.__doc__)
