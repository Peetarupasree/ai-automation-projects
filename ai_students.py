from google import genai
import csv

client = genai.Client()

with open("students.csv") as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        prompt = "Write a serious one line welcome for " + row[0] + " from " + row[2]
        response = client.models.generate_content(model="gemini-3.5-flash", contents=prompt)
        print(response.text)