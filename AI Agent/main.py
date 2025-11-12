"""

import re
from datetime import datetime

# --------------------------
# 1️⃣ Define functions
# --------------------------

def say_hello():
    return "Hello there! 👋"

def get_weather(city):
    return f"The weather in {city} is currently sunny ☀️"

def calculate_sum(a, b):
    total = a + b
    return f"The sum of {a} and {b} is {total}"

# --------------------------
# 2️⃣ Define intents (instead of responses, we use actions)
# --------------------------

intents = [
    {
        "tag": "greeting",
        "patterns": ["hello", "hi", "hey"],
        "action": "say_hello"
    },
    {
        "tag": "weather",
        "patterns": [r"weather in (\w+)", r"what's the weather in (\w+)"],
        "action": "get_weather"
    },
    {
        "tag": "sum",
        "patterns": [r"sum of (\d+) and (\d+)", r"add (\d+) and (\d+)" , r"addition of (\d+) and (\d+)"],
        "action": "calculate_sum"
    }
]

# --------------------------
# 3️⃣ Chatbot logic
# --------------------------

def chatbot_response(user_input):
    user_input = user_input.lower().strip()

    for intent in intents:
        for pattern in intent["patterns"]:
            match = re.search(pattern, user_input)
            if match:
                action_name = intent["action"]
                func = globals()[action_name]  # get the function by name

                # If function takes parameters from regex groups
                if match.groups():
                    params = match.groups()
                    result = func(*[convert_param(p) for p in params])
                else:
                    result = func()

                return result

    return "Sorry, I didn't understand that 🤔"

# --------------------------
# 4️⃣ Helper to convert strings to numbers when possible
# --------------------------
def convert_param(value):
    try:
        return int(value)
    except ValueError:
        return value

# --------------------------
# 5️⃣ Test it out
# --------------------------

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Bot: Goodbye! 👋")
        break
    print("Bot:", chatbot_response(user_input))




"""













# -*- coding: utf-8 -*-
"""
Created on Tue Nov 5 2025
@author: Seif
"""

import nltk
import numpy as np
import json
import random
import pickle
import os

from nltk.stem import WordNetLemmatizer
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
from tensorflow.keras.optimizers import SGD

# -------------------------- 1️⃣ Define functions (actions)
def say_hello():
    return "Hello there! 👋"

def get_weather(city):
    return f"The weather in {city} is currently sunny ☀️"

def calculate_sum(a, b):
    total = a + b
    return f"The sum of {a} and {b} is {total}"

# -------------------------- 2️⃣ Load intents
with open("intents.json") as file:
    intents = json.load(file)

# -------------------------- 3️⃣ Preprocessing
lemmatizer = WordNetLemmatizer()

words = []
classes = []
documents = []
ignore_words = ['?', '!']

for intent in intents['intents']:
    for pattern in intent['patterns']:
        # Replace placeholders with generic words for training
        pattern_text = pattern.replace("{city}", "city").replace("{number1}", "num").replace("{number2}", "num")
        w = nltk.word_tokenize(pattern_text)
        words.extend(w)
        documents.append((w, intent['tag']))
        if intent['tag'] not in classes:
            classes.append(intent['tag'])

words = [lemmatizer.lemmatize(w.lower()) for w in words if w not in ignore_words]
words = sorted(list(set(words)))
classes = sorted(list(set(classes)))

# Save words and classes
pickle.dump(words, open('words.pkl', 'wb'))
pickle.dump(classes, open('classes.pkl', 'wb'))

# -------------------------- 4️⃣ Create training data
training = []
output_empty = [0] * len(classes)

for doc in documents:
    bag = []
    pattern_words = [lemmatizer.lemmatize(word.lower()) for word in doc[0]]
    for w in words:
        bag.append(1 if w in pattern_words else 0)
    output_row = list(output_empty)
    output_row[classes.index(doc[1])] = 1
    training.append([bag, output_row])

random.shuffle(training)
train_x = np.array([x[0] for x in training])
train_y = np.array([x[1] for x in training])

# -------------------------- 5️⃣ Build or load model
if os.path.exists("chatbot_model.h5"):
    from tensorflow.keras.models import load_model
    model = load_model("chatbot_model.h5")
    print("✅ Model loaded from file.")
else:
    model = Sequential()
    model.add(Dense(128, input_shape=(len(train_x[0]),), activation='relu'))
    model.add(Dropout(0.5))
    model.add(Dense(64, activation='relu'))
    model.add(Dropout(0.5))
    model.add(Dense(len(train_y[0]), activation='softmax'))

    sgd = SGD(learning_rate=0.01, decay=1e-6, momentum=0.9, nesterov=True)
    model.compile(loss='categorical_crossentropy', optimizer=sgd, metrics=['accuracy'])

    hist = model.fit(train_x, train_y, epochs=150, batch_size=5, verbose=1)
    model.save("chatbot_model.h5")
    print("✅ Model created and saved successfully.")











