import threading
import time 

def greet():
    time.sleep(2)
    print(" Hello from Thread")
   
def greet1():
    time.sleep(5)
    print(" Hello")

def greet2():
    print(" Welcome in Threading")    

t1=threading.Thread(target=greet) 
t2=threading.Thread(target=greet1) 
t3=threading.Thread(target=greet2) 
t1.start()
t2.start()
t3.start()
t1.join()     #main program wait for t1 
print("main program ended")
