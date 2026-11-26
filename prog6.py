import threading
lock=threading.Lock()

def task():
    lock.acquire()
    try:
        print("inside Lock")
    finally:
        lock.release()    

t1=threading.Thread(target=task) 
t1.start()        