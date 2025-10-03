import random
import datetime
import openai

openai.api_key = "YOUR_OPENAI_API_KEY"

def suggest_post_time():
    hours = [9, 12, 18, 21]
    best_hour = random.choice(hours)
    return str(datetime.datetime.now().replace(hour=best_hour, minute=0, second=0))

def generate_caption(topic):
    prompt = f"Write a catchy social media caption about {topic}"
    response = openai.Completion.create(
        model="text-davinci-003",
        prompt=prompt,
        max_tokens=40
    )
    return response.choices[0].text.strip()
