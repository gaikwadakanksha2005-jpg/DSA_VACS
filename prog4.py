import threading
def greet(name,age):
    print("Hello",name)
    print("This is Age:",age)
t1=threading.Thread(target=greet,args=(12,"Arav",))
t1.start()
t1.join()    