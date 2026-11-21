def deleteIndex(arr:list[int],p:int)->list[int]:
    result=[]
    for i in range(len(arr)):
        if i!=p:
            result.append(arr[i])
    result.append(0)
    return result    
arr=list(map(int,input("Enter number:").split(",")))
p=int(input("Enter Position:"))
print(deleteIndex(arr,p))     