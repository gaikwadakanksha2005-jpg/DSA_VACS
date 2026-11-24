#Insert first into Last
def arrLeftRotate(arr:list[int],r:int)->list[int]:
    r=r%len(arr)   #if r is bigger than list 
    for i in range(r):  #loop rotation r time
        first=arr.pop(0) #remove first element
        arr.append(first) #first element append into last
    return arr #return array
arr=list(map(int,input("Enter Element:").split(","))) #Enter a Element in array list
r=int(input("Enter R:")) #Enter Rotation time
print(arrLeftRotate(arr,r))  #print Final list
