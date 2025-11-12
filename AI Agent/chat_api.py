# -*- coding: utf-8 -*-
from flask import Flask, request, jsonify
from flask_cors import CORS
import nltk
import numpy as np
import pickle
import json
import random
import re
from tensorflow.keras.models import load_model

app = Flask(__name__)
CORS(app)  # This will allow all origins (you can restrict it to your Laravel domain if needed)

# ---------------- Load model, words, classes, intents ----------------
model = load_model("chatbot_model.h5")
words = pickle.load(open("words.pkl", "rb"))
classes = pickle.load(open("classes.pkl", "rb"))
with open("intents.json") as file:
    intents = json.load(file)

lemmatizer = nltk.WordNetLemmatizer()

# ---------------- Helper functions ----------------
def clean_up_sentence(sentence):
    sentence_words = nltk.word_tokenize(sentence)
    sentence_words = [lemmatizer.lemmatize(w.lower()) for w in sentence_words]
    return sentence_words

def bow(sentence, words):
    sentence_words = clean_up_sentence(sentence)
    bag = [0] * len(words)
    for s in sentence_words:
        for i, w in enumerate(words):
            if w == s:
                bag[i] = 1
    return np.array(bag)

def predict_class(sentence):
    p = bow(sentence, words)
    res = model.predict(np.array([p]))[0]
    ERROR_THRESHOLD = 0.25
    results = [[i, r] for i, r in enumerate(res) if r > ERROR_THRESHOLD]
    results.sort(key=lambda x: x[1], reverse=True)
    return [{"intent": classes[i], "probability": str(r)} for i, r in results]

# ---------------- Action functions ----------------
import requests

def call_laravel(action, data):
    url = "http://localhost:8000/api/execute"  # Laravel endpoint
    response = requests.post(url, json={"action": action, **data})
    if response.status_code == 200:
        return response.json().get("result", "No result")
    else:
        return "Laravel function failed ❌"

def say_hello():
    return "Hello there! 👋"

def calculate_sum(a, b):
    return call_laravel("calculate_sum", {"a": a, "b": b})

def get_weather(city):
    return call_laravel("get_weather", {"city": city})

# ---------------- Get response ----------------
def get_response(intent_name, user_input):
    for i in intents['intents']:
        if i['tag'] == intent_name:
            action_name = i.get('action')
            if action_name:
                func = globals()[action_name]

                if action_name == "calculate_sum":
                    nums = re.findall(r'\d+', user_input)
                    if len(nums) >= 2:
                        return func(int(nums[0]), int(nums[1]))
                    else:
                        return "Please provide two numbers 🙂"

                elif action_name == "get_weather":
                    match = re.search(r'in ([A-Za-z ]+)', user_input)
                    if match:
                        city = match.group(1).strip()
                        return func(city)
                    else:
                        return "Please specify a city 🌍"

                return func()
            else:
                return random.choice(i.get('responses', ["Sorry, I didn't understand that 🤔"]))
    return "Sorry, I didn’t understand that 🤔"

# ---------------- Flask route ----------------
@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    if not data or 'message' not in data:
        return jsonify({'reply': "No message provided"}), 400
    message = data['message']
    intents_list = predict_class(message)
    if intents_list:
        tag = intents_list[0]['intent']
        reply = get_response(tag, message)
    else:
        reply = "Sorry, I didn’t understand that 🤔"
    return jsonify({'reply': reply})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
