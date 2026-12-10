import threading
import time

resource = threading.Lock()
high_priority = threading.Event()


def high_priority_task():
    for i in range(5):
        with resource:
            print("high priority thread: ", i)
            high_priority.set()
            time.sleep(0.5)

            
def low_priority_task():
    high_priority.wait()
    for i in range(3):
        acquired = resource.acquire(timeout=1)
        if acquired:
            try:
                print("Low priority thread:", i)
            finally:
                resource.release()
        else:
            print("Low priority thread is waiting")


t1 = threading.Thread(target=high_priority_task)
t2 = threading.Thread(target=low_priority_task)

t1.start()
t2.start()

t1.join()
t2.join()