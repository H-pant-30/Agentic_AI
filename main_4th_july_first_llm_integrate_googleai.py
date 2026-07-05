from google import genai
from dotenv import load_dotenv
import os
load_dotenv()

api_key=os.getenv("GEMINI_KEY")
model=os.getenv("MODEL_GEMINI")



client = genai.Client(api_key=api_key)

def main():
    while True:
        user = input("Hi let me know how can i help you: ")
        if user.lower()=="exit":
            break

        Response = client.interactions.create(
            input=user,
            model=model,

        )

        print(Response.output_text)

        
        '''response = client.models.generate_content(
            model=model,
            contents=user
        )

        print(response.text)'''


if __name__ == "__main__":
    main()
