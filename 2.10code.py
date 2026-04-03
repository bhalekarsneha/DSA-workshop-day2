#wap to count the number of words in a string 
#logic: use loop to count spaces and words
#input : this is a sentece
#output : 4

a = "this is a my sentece"
count = 1
for i in a:
    if i == ' ':
        count+=1
print(count)        

