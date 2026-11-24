#Add last element to first
def arrRightRotate(arr:list[int],r:int)->list[int]:
    r=r%len(arr)  #if r is bigger than list 
    for i in range(r): #loop rotation r time
        last=arr.pop()  #remove last element 
        arr.insert(0,last) #add last element into first
    return arr             #retrun array
arr=list(map(int,input("Enter number:").split(","))) #Enter array list
r=int(input("Enter a R:")) #Enter Rotation Size
print(arrRightRotate(arr,r)) #Final list print 
