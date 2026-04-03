# # name = "sneha"

# # for i in name:
# #     print(i)
    

# #wap to remove the duplicate
# name = "snehabhalekar"
# newname = ""
# for i in name:
#     if i not in newname:
#         newname += i

# print(name)
# print(newname) 


# for i in range(5,0,-1):
#     print(i)


# print("")

# for i in range(10,0,-2):
#     print(i)


name="mumbai"
     #012345
newname=""
n = len(name)

for i in range(n-1,-1,-1):
    newname += name[i]

print(newname)