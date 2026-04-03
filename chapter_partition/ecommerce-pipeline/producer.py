from kafka import KafkaProducer
import json
import time
import random
import requests
from datetime import datetime

producer=KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v:json.dumps(v).encode("utf-8"),
    key_serializer=lambda k:json.dumps(k).encode("utf-8")
)

sellers=["Amazon","Flipkart","Meesho"]


def fetch_products():

    response=requests.get("https://dummyjson.com/products")
    print(response.status_code)
    data=response.json()
    return data["products"]

def produce_orders():

    products=fetch_products()
    order={}

    while True:
        product=random.choice(products)
        quantity = random.randint(1, 5)
        order = {
        "seller": random.choice(sellers),
        "product_name": product["title"],
        "price": product["price"],
        "quantity":quantity,
        "total": round(product["price"] * quantity, 2),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        producer.send("orders", key=order["seller"], value=order)
        print(f"Produced order: {order}")
        time.sleep(0.5)

if __name__=="__main__":
    produce_orders()
