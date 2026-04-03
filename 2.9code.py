#wap to check if the character counts if two string are anagrams of each other 
#sample input "listen"and "silent"
#expected output "anagram"

# a = "listen"
# b = "silent"
# if len(a)!=len(b):
#     print("it is  not anagram")
# else:
#     print("it is anagram")    


a = "listen"
b = "silent"
if sorted(a)==sorted(b):
    print("it is  anagram")
else:
    print("it is not anagram")     