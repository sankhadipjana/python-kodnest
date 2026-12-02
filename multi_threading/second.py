import time
import threading

print("Tasks Started")

def print_numbers():
    print(f"Hello from {threading.current_thread().name}!")
    for i in range(1, 6):
        print(f"Number: {i}")
        time.sleep(3)

def print_letters():
    print(f"Hello from {threading.current_thread().name}")
    for letter in "ABCDE":
        print(f"Letter : {letter}")
        time.sleep(1)

# create Threads
t1 = threading.Thread(target=print_numbers, name="Thread1")
t2 = threading.Thread(target=print_letters, name="Thread2")

# start threads
t1.start()
print(f"The {threading.current_thread().name} is {t1.is_alive()}") # True

# wait - join()
t1.join()

t2.start()
print(f"The {threading.current_thread().name} is {t1.is_alive()}") # False
t2.join()

print("All tasks are completed!")