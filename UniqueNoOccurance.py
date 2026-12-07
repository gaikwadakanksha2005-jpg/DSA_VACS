def uniqueOcurrences(arr):
    freq={}
    for num in arr:
        if num in freq:
            freq[num]=freq[num]+1
        else:
            freq[num]=1
    counts=list(freq.values()) 
    return len(counts)==len(set(counts))
arr=list(map(int,input("Enter no:").split()))
print(uniqueOcurrences(arr))           