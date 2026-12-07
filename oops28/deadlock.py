import threading
import time

barmastara = threading.Lock()
pashupatastra = threading.Lock()


def Rama():
    barmastara.acquire()
    print("barmastara is accquired by Rama")
    time.sleep(1)

    pashupatastra.acquire()
    print("pashupatastra is accquired by Rama")

    barmastara.release()
    pashupatastra.release()


def Ravana():
    pashupatastra.acquire()
    print("pashupatastra is accquired by Ravana")
    time.sleep(1)

    barmastara.acquire()
    print("baramastra is accquired by Ravana")

    pashupatastra.release()
    barmastara.release()


t1 = threading.Thread(target=Rama)
t2 = threading.Thread(target=Ravana)
t1.start()
t2.start()

t1.join()
t2.join()

print("Program Comp-leted")