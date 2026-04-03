#wap to check if given string is palindrome

name ="racecar"   
print(name)
print(name[::-1])

if name == name[::-1]:
    print("palindrome string")
else:
    print("not palindrome string")    