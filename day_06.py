def write_number():
    user_input = input("Введите число: ")
    try:
        number = int(user_input)
        print("Ты ввел:", number)
    except:
        print("Ошибка! Это не число")

write_number()