import json

def setup():
    with open('./ressources/learning_books.json') as file:
        data = json.load(file)
        return data