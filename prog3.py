import threading
import time 

def greet():
    time.sleep(2)
    print(" Hello from Thread")
   
t1=threading.Thread(target=greet) 
t1.start()
t1.join
print("Main program ended")
