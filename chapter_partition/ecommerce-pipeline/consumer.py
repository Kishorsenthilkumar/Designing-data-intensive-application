from kafka import KafkaConsumer
import json

consumer=KafkaConsumer(
    "orders",
    group_id="consumer_1",
    value_deserializer=lambda v:json.loads(v.decode("utf-8")),
    key_deserializer=lambda k:json.loads(k.decode("utf-8"))

)

if __name__ == "__main__":
    for message in consumer:
        print(f"Partition: {message.partition} | Seller: {message.key} | Product: {message.value['product_name']} | Total: {message.value['total']}")
