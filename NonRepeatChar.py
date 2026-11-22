def firstuniqChar(s:str)->int:
    count={}
    for ch in s:
        if ch in count:  
            count[ch]+=1  #if char already count and then it repeat so increase by 1
        else:
            count[ch]=1  #if char not count so set count to 1
    for i,ch in enumerate(s): #enumerate give both index and character
        if count[ch]==1:
            return i
        
    return -1 #return -1 when char are repeated
s=input("Enter String:")
print(firstuniqChar(s))                    