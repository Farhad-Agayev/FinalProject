import random
import os
from dotenv import load_dotenv
from google import genai



def generate_result():
    real_goals = random.randint(0,5)
    barsa_goals = random.randint(0,5)

    print("\n===== РЕЗУЛЬТАТ МАТЧА =====")
    print("Реал Мадрид", real_goals, ":", barsa_goals, "Барселона")


    if real_goals > barsa_goals:
        return "Реал Мадрид"

    elif barsa_goals > real_goals:
        return "Барселона"

    else:
        return "Ничья"


def analyze_result(result):
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return "AI: API-ключ не найден!"

    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model = "gemini-3.5-flash-lite",
        contents = f"""
                   Ты футбольный аналитик.
                   Результат нашего вымышленного матча: {result}.
                   Напиши короткий анализ этого результата.
                   """
        )

        return response.text
    except Exception as e:
        return "Ошибка AI: " + str(e)


