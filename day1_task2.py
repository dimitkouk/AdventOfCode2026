num=[]
with open("day1.txt") as data:
    for line in data:
        x=int(line.strip())
        num.append(x)

# ------------------------ data ok-----------------------------------

#--------create a dictionary for each number found---------------------

freq={} #frequencies

for x in num:
    if x in freq:
        freq[x]=freq[x]+1
    else:
        freq[x]=1


#print (freq)
product= 1

for i in range(3):
    min=1000
    minNum=-1
    for x,value in freq.items():
        #print(x,"->>",value)
        if (value<min):
            min=value
            minNum=x
    product= product *minNum
    #print(minNum)
    freq.pop(minNum)



print("Result is=",product)
        


