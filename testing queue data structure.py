queue = [None] * 5
max_size = 5
front = 0
rear = 2


def new_input():
    return input("Enter a value to add to the queue: ")


def enqueue(value):
    global front, rear, queue
    if rear + 1 >= max_size:
        print("Error: queue is full")
        return False
    if front == -1:  
        front = 0
    rear += 1
    queue[rear] = value
    print(f"{value} added to queue")
    print(f"Current queue: {queue}")
    return True


def dequeue():
    global front, rear, queue
    if front == -1 or front > rear:
        print("Underflow error: queue is empty")
        return False
    removed = queue[front]
    queue[front] = None
    front += 1
    if front > rear:
        front = -1
        rear = -1
    print(f"{removed} removed from queue")
    print(f"Current queue: {queue}")
    return True    

        
def main():
    while True:
        print("Please pick a choice:")
        print("1. Enqueue")
        print("2. Dequeue")

        

        pick = input("Enter your choice here: ")
        if pick == "1":
            value = new_input()
            enqueue(value)

        elif pick == "2":
            dequeue()
main()
 



















