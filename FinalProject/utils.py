def check_prediction(prediction,result):
    if prediction == result:
        print("Поздравляем!!")
        return True

    else:
        print("Сожалеем(")
        return False