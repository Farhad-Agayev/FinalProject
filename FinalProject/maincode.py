from auth import registration, login_user
from database import load_users, save_users, load_history, save_history
from ai import generate_result,  analyze_result
from utils import check_prediction

def play_match(user):
    print("\n===== REAL MADRID VS BARCELONA =====")
    print("1. X1")
    print("2. X")
    print("3. X2")

    choice = input("Введите номер ставки: ")

    if choice == "1":
        prediction = "Реал Мадрид"

    elif choice == "2":
        prediction = "Ничья"

    elif choice == "3":
        prediction = "Барселона"

    else:
        print("Такого выбора нет.")
        return

    result = generate_result()

    print("\n==== АНАЛИЗ ====")
    analysis = analyze_result(result)
    print(analysis)

    if check_prediction(prediction, result):
        user["balance"] += 100
        print("+ 100 AZN!")

    else:
        print("Ничего.")

    users = load_users()

    for item in users:
        if item["login"] == user["login"]:
            item["balance"] = user["balance"]

    save_users(users)

    history = load_history()

    history.append({
        "login": user["login"],
        "prediction": prediction,
        "result": result
    })

    save_history(history)

    print("Ваш баланс:", user["balance"])



def user_menu(user):
    while True:
        print("\n===== MISLI.AZ =====")
        print("Пользователь:", user["login"])
        print("Баланс:", user["balance"])
        print("1. Играть")
        print("2. Выйти из аккаунта")

        choice = input("Выберите действие: ")


        if choice == "1":
            play_match(user)

        elif choice == "2":
            break

        else:
            print("Такого выбора нет")


while True:
    print("\n===== MISLI.AZ =====")
    print("1. Вход")
    print("2. Регистрация")
    print("3. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        user = login_user()

        if user is not None:
            user_menu(user)

    if choice == "2":
        registration()


    elif choice == "3":
        break


    else:
        print("Выберите действие")