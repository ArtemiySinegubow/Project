import os
from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import Chat

load_dotenv()

def AskGigaChat(question):
    gigachat_api = os.getenv("GIGACHAT_API")
    if not gigachat_api: 
        return gigachat_api
    try:
        client = GigaChat(
            credentials = gigachat_api,
            base_url="https://api.giga.chat/v1",
            verify_ssl_certs = False,
            timeout = 30
        )
        chat = Chat(
            model = "GigaChat-2",
            messages = [
                {"role": "system", "content": "Отвечай в формате    ДАНО/НАЙТИ/РЕШЕНИЕ/ОТВЕТ    никаких лишних слов!!!"},
                {"role": "user", "content": "Реши x + 2 = 5"},
                {"role": "assistant", "content": "Дано: x+2=5\nНайти: x\nРешение: x=5-2\nОтвет: x=3"},
                {"role": "user", "content": question}
            ],
            temperature = 0.5,
            max_tokens = 1000
        )
        response = client.chat(chat)
        if response.choices: return response.choices[0].message.content
        else: return "Nah"
    except Exception as e: return f"Error {str(0)}"
 

def main():   
    while True:
        question = input()
        if question == "stop": break
        elif not question: continue
        else: print(AskGigaChat(question))
        
if __name__ == "__main__":
    main()