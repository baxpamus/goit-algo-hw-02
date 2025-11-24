from queue import Queue
import time

queue = Queue()
uid = 0

def generate_request(task):
    global uid
    uid += 1
    queue.put(task)
    print(f"Request #{task} added / {queue.qsize()}")

def process_request():
    if not queue.empty():
        request = queue.get()
        print(f"Request #{request} is being processed... / {queue.qsize()}")
    else:
        print("Queue is empty")

if __name__ == "__main__":
    while True:
        generate_request(input("Enter task: "))
        process_request()
        time.sleep(1)
