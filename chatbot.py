from google import genai
API_KEY = "AQ.Ab8RN6KWyCcDz7jChcVhSqmQ8S9hF1hm6wcYdD3PGj31BbPCHw"
MODEL = "gemini-2.5-flash"
client = genai.Client(api_key=API_KEY)

print("Simple AI Chatbot")
print("Type 'bye' to exit.\n")

while True:

    q = input("User: ")

    if q.lower() == "bye":
        print("Bot: Thanks for using the chatbot!")
        break

    response = client.models.generate_content(
        model=MODEL,
        contents=q
    )

    print("Bot:", response.text)
