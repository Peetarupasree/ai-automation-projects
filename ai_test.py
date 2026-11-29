from google import genai

client = genai.Client()
response = client.models.generate_content(model="gemini-3.5-flash", contents="Say hello to Rupasree in one short sentence")
print(response.text)