from concurrent.futures import TimeoutError
from google.cloud import pubsub_v1
from datetime import datetime
import argparse
import threading
import sys

project_id = "data-engr-sammons-simsamm"
subscription_id = "my-sub"

# Parse command line
parser = argparse.ArgumentParser()
parser.add_argument('-t', type=int, default=None) # -t option
parser.add_argument('-n', type=int, default=None) # -n option
args = parser.parse_args()

timeout = args.t #max time to run program
max_messages = args.n #max messages to receive

subscriber = pubsub_v1.SubscriberClient()
# The `subscription_path` method creates a fully qualified identifier
# in the form `projects/{project_id}/subscriptions/{subscription_id}`
subscription_path = subscriber.subscription_path(project_id, subscription_id)

#Count messages
message_count = 0
count_lock = threading.Lock() #needed for thread-safe counting
done_event = threading.Event() #control when threads stop

def print_totals(start_time, message_count):
    '''Prints totals from receiver run'''
    total_time = datetime.now() - start_time
    print(f"\nTotal messages received: {message_count} in {total_time}")

def callback(message: pubsub_v1.subscriber.message.Message) -> None:
    '''Acknowledges and counts messages, stops if at max messages'''
    message.ack()
    global message_count
    with count_lock:
        message_count += 1
        if not (message_count % 10000):
            print(f"Received {message_count} messages so far...")
        if max_messages is not None and message_count >= max_messages:
            done_event.set() #stop signal for main thread


streaming_pull_future = subscriber.subscribe(subscription_path, callback=callback)
print(f"Listening for messages on {subscription_path}..\n")

# Wrap subscriber in a 'with' block to automatically call close() when done.
with subscriber:
    try:
        start_time = datetime.now() # start timer
        if timeout is not None: # use timeout if set
            done_event.wait(timeout=timeout) 
        else:
            done_event.wait()
        streaming_pull_future.cancel()  
        streaming_pull_future.result()  
    except (TimeoutError, KeyboardInterrupt):
        streaming_pull_future.cancel()  # Trigger the shutdown.
        streaming_pull_future.result()  # Block until the shutdown is complete.

# Print runtime information
print_totals(start_time, message_count)
