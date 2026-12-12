shopping_list = ["хлеб", "молоко", "гвозди", "сыр"]
prices = {"хлеб": 50, "молоко": 80, "гвозди": 10, "сыр": 300}

def check_shop(my_list):
    for i in my_list:
        if i == "гвозди":
            print("гвозди в список не идут, это ремонт!")
        else:
            print("продукт:", i, "цена:", prices[i])

check_shop(shopping_list)