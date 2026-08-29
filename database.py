import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

mongo_uri = os.getenv("MONGODB_URI")

client = MongoClient(mongo_uri)

db = client["hummingbird_ai_test"]

products = db["products"]


def search_products(category=None, availability=None, name=None):
    query = {}

    if category:
        query["category"] = category

    if availability:
        query["availability"] = availability

    if name:
        query["name"] = {
            "$regex": name,
            "$options": "i"
        }

    return list(products.find(query, {"_id": 0}))