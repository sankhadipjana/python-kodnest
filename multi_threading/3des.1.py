import time
import threading

balance = 1000
lock = threading.Lock()

def withdraw(amt):
    global balance
    lock.acquire()
    try:
        current_balance = balance
        time.sleep(0.1)
        balance = current_balance - amt
        print("withdrawal ", amt)
        print("Remaining ", balance)
    finally:
        lock.release()

t1 = threading.Thread(target=withdraw, args=(300, ))
t2 = threading.Thread(target=withdraw, args=(400, ))

t1.start()
t2.start()

t1.join()
t2.join()

print("Final Balance", balance)