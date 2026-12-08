
from database import load_users, save_users

def registration():
    print("\n===== РЕГИСТРАЦИЯ =====")

    login = input("Введите логин: ")
    password = input("Введите пароль: ")

    if login == "" or password == "":
        print("Заполните все поля.")
        return

    users = load_users()

    for user in users:
        if user["login"] == login:
            print("Такой пользователь уже существует.")
            return




    new_user = {"login": login,
                "password": password,
                "balance": 100}

    users.append(new_user)
    save_users(users)


    print("Регистрация прошла успешна!")


def login_user():
    print("\n===== ВХОД =====")

    login =  input("Введите логин: ").strip()
    password = input("Введите пароль: ")

    users = load_users()



    for user in users:
        if user["login"] == login and user["password"] == password:
            print("Вы успешно вошли!")
            return user

    print("Неверный логин или пароль!")
    return None