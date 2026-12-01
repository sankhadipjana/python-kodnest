import threading
import time


def print_numbers():
    for i in range(1, 6):
        print(i)
        time.sleep(1)  # Small delay to observe concurrent execution


def print_letters():
    for letter in ['a', 'b', 'c', 'd', 'e']:
        print(letter)
        time.sleep(1)


# Create threads for each function
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)

# Start both threads
t1.start()
t2.start()

# Wait for both threads to finish before exiting
t1.join()
t2.join()