import random

quotes = [
"Success is built daily",
"Consistency beats motivation",
"Small progress matters",
"Focus on improvement"
]

def get_quote():

    return {"quote": random.choice(quotes)}