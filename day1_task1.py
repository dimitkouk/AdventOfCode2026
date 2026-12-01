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
max=[-1,-1,-1] #max[0]>max[1]>max[2] #value
maxNum=[-1,-1,-1] #number repeatd

for x,value in freq.items():
    #print (x,"->",value)
    if value>max[0]:
        max[2]=max[1]
        max[1]=max[0]
        max[0]=value
        maxNum[2]=maxNum[1]
        maxNum[1]=maxNum[0]
        maxNum[0]=x
    elif value>max[1]:
        max[2]=max[1]
        max[1]=value
        maxNum[2]=maxNum[1]
        maxNum[1]=x
    elif value>max[2]:
        max[2]=value
        maxNum[2]=x

#print (freq)
#print (max)
#print(maxNum)
gin=maxNum[0]*maxNum[1]*maxNum[2]
print(gin)
        


