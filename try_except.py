try:
    n = int(input('> '))
except ValueError:
    print('no digit!')
except TypeError:
    print('no type!')
except TypeError:
    print('no type!')
else: #Если ошибки не произошло
    print(n)
finally:
    print('Всегда')

# try:
#     file = open('text1.txt','a',encoding='utf-8')
#     s = file.read()
# except Exception as err:
#     print('Ошибка',err)
# finally:
#     file.close()