def safe_divide():
    num = input("Введите ваше число: ")

    try:
        result = 10 / int(num)
    except:
        return "На ноль делить нельзя!"
    else:
        return f"Деление прошло успешно! Результат: {result}"
    finally:
        print("Программа завершена!")

print(safe_divide())