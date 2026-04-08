# name = "harsh"
# number = "123_456_789"
# print(len(name)) #length of string
# print(name.find("h")) #find first occurences
# print(name.rfind("h")) #find last occurences
# print(name.capitalize()) #Harsh
# print(name.upper()) #HARSH
# print(name.lower()) #lower
# print(name.isdigit()) #return true if string contains only digits
# print(name.isalpha())#return true if string contains only alphabets
# print(number.count("_")) #conut occurences
# print(number.replace("_" , " ")) #replace all occurences
# print(help(str))


# # Q> validating username
# username = input("enter usernmae:")

# if len(username) > 12:
#     print("cannot be more than 12 chars")
# elif username.count(" ") > 0:
#     print("space not allowed")
# elif username.isalpha() == False:
#     print("digits not allowed")
# else:
#     print("valid username")


#indexing string [start:end:step]
username = "harsh ambekar"
print(username[0])
print(username[0 : username.find(" ")])
print(username[-1]) #indexing from back
print(username[::2]) #every 2nd number
print(username[::-1]) #reverse

# FORMAT SPECIFIERS
price1 = 6868763.14684
print(f"{price1:.3f}") #:.nf accuracy upto n decimal values
print(f"{price1:10}") # :n takes n space to print number if its less than n
print(f"{price1:010}") #instead space adds 0
print(f"{price1:<10}") #shifts to left side
print(f"{price1:>10}") #shifts to right side(default)
print(f"{price1:^10}") #shifts to center
print(f"{price1:+}") #positive number is preceeded with +
print(f"{price1: }") #positive number is preceeded with 
print(f"{price1:,}") #numbers seperated with , 
#can be combined 