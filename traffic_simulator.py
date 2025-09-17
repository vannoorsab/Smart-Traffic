import json
import random
import time
from google.cloud import pubsub_v1

# Replace with your GCP project ID and Pub/Sub topic
project_id = "YOUR_GCP_PROJECT_ID"
topic_id = "traffic-data"

publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(project_id, topic_id)

intersections = ["A1", "A2", "B1"]

while True:
    data = {
        "intersection": random.choice(intersections),
        "vehicle_count": random.randint(5, 50),
        "avg_speed": random.randint(10, 50),
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }
    publisher.publish(topic_path, json.dumps(data).encode("utf-8"))
    print("Published:", data)
    time.sleep(2)  # 2 seconds interval
