import threading
import time

def task():
    for i in range(5):
        print("Background Task:", i)
        time.sleep(3)

t = threading.Thread(target=task, daemon=False)
# t.daemon = True
t.start()
print("Main thread completed")

def display(name):
    print("Welcome", name)

# Fix: pass args as a tuple with a trailing comma
t1 = threading.Thread(target=display, args=("gamana",))
t1.start()