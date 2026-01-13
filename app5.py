import google.generativeai as genai

genai.configure(api_key="AIzaSyDOXWskd4BZefgupnW2qy-UNNh7Xun4lZM")

for m in genai.list_models():
    print(m.name)