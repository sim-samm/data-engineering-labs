from google.cloud import pubsub_v1
import json
from datetime import datetime

#Get project data
project_id = "data-engr-sammons-simsamm"
topic_id = "my-topic"

publisher = pubsub_v1.PublisherClient()
# The `topic_path` method creates a fully qualified identifier
# in the form `projects/{project_id}/topics/{topic_id}`
topic_path = publisher.topic_path(project_id, topic_id)

start_time = datetime.now()
message_count = 0
with open("bcsample.json", "r") as infile:
    # Each line represents a bus json object
    for line in infile:
        bus = json.loads(line)
        vehicle_id = bus['vehicle_id']
        crumbs = bus['crumbs']
        # print(f"Publishing crumbs from vehicle {vehicle_id}")

        # Process crumbs for each bus
        futures = []
        for crumb in crumbs:
            message_count += 1
            data_str = json.dumps(crumb)
            data = data_str.encode("utf-8") # Data must be a bytestring
            future = publisher.publish(topic_path, data) #future returned when pubhlishing
            futures.append(future)

        for future in futures: #ensure each has published
            future.result()

# Print Success message
total_time = datetime.now() - start_time
print(f"Published {message_count} messages to {topic_path} in {total_time}.")
