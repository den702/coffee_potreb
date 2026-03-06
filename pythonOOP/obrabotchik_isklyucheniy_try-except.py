# x=int(input("введите число"))
# x+=5
# print(x)



# try:
#     x = int(input("введите число"))
#     x+=5
#     print(x)
# except ValueError:
#     print("Введите лучше число")


# x=0
# while x==0:
#     try:
#         x = int(input("введите число"))
#         x+=5
#         print(x)
#     except ValueError:
#         print("Введите лучше число")


# try:
#     x=5/1
#     x=int(input())
# except ZeroDivisionError:
#     print("Деление на ноль")
# except ValueError:
#     print("Вы ввели что то не так")
# else:
#     print("else")
# finally:
#     print("Finally")


try:
    with open('text.txt', 'r',encoding='utf-8') as file:
        print(file.read())
except FileNotFoundError:
    print("Файл не найден")
