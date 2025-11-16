from http.client import responses

from fastapi import FastAPI

from app.initializer import setup
from app.parser import parse_item, parse_topic

# SETUP
data = setup()
app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/learning/{topic}/{item}")
def read_item(topic: str, item: str):
    response = parse_item(data, topic, item)
    return response

@app.get("/learning/{topic}")
def read_topic(topic: str):
    response = parse_topic(data, topic)
    return response
