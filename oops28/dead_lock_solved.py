import threading

print("=====Deadlock prevented ==========")

import threading
import time

barmastara = threading.Lock()
pashupatastra = threading.Lock()


def Rama():
    with barmastara:
        print("baramastara is accquired by Rama")
        with pashupatastra:
            print("pashupatastra is accquired by Rama")


def Ravana():
    with barmastara:
        print("pashupatastra is accquired by Ravana")
        with pashupatastra:
            print("baramastra is accquired by Ravana")


t1 = threading.Thread(target=Rama)
t2 = threading.Thread(target=Ravana)
t1.start()
t2.start()

t1.join()
t2.join()

print("Program Comp-leted")