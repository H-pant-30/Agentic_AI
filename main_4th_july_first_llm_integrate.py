from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

api_key=os.getenv("GROQ_API_KEY")
model=os.getenv("MODEL_GROQ")

client =Groq(api_key=api_key)
x = 1
while True:
    if x==1:
        var1="Hi How can i help you: "
    else:
        var1="Anything else you want's to know: "

    user= input(var1)
    x = x + 1
    if user.lower()== "exit":
        break


    response = client.chat.completions.create(
        model=model,
        messages=[{"role":"user","content":user}],
        max_tokens=20,
        temperature=0.0
    )

    print(response.choices[0].message.content)