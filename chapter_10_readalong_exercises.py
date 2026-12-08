"""
Chapter 10 Readalong Exercises
"""

#Mutable!
empty_list = []
num_list = [1,2,3]
string_list = ["list", "of", "strings"]
list_list = [empty_list, num_list, string_list]

"""
for string in string_list:
    print(string)


for i in range(len(string_list)):
    print(string_list[i])

    
print(len(list_list))

for list in list_list:
    print(list)

for x in []:
    print("Nothing happened.")
    
"""

num_string_list = num_list + string_list #Concat more elements, result is new string
double_num_list = num_list * 2 #Repeat

#print(num_string_list)
#print(double_num_list)

#print(string_list[:])
#print(string_list[::-1])
#print(string_list[1:])
#print(string_list[:2])
#print(string_list[:-1])


string_list[1:2] = ["OF", "STRINGS"]
string_list.append("AWESOME") #Changes list, no return value
string_list.extend(["SO", "COOL"])
string_list.sort()

#print(string_list)

count = 0
count += 1 #or count = count + 1

#print(sum(num_list))

"""
Map
Filter 
Reduce
"""

string_list.pop() #Pop returns element removed. Can input an index number
print(string_list.pop(1))
del string_list[1]

string_list.remove("SO")

print(string_list)

print(list(num_list))

print("A bunch of words".split())

print("A bunch of words".split("of"))


print("".join(string_list))

print(" ".join(string_list))

#is checks if the variables point to the same object. Not the same as comparison, such as ==, which will just check if they are the same value.

#E.g. Below!

a = [1,2,3]

b = a

c = [1,2,3]

print(a is b) 

print(a is c) 

#A variable with an object is a reference. Altering using one reference will carry to any other objects with the same reference.

a.append(4) #Since it's mutable, we can do this

print(a)

print(b)


def delete_head(list):
    del list[0]

delete_head(b)

print(a,b) #Alters both!

#Please avoid when using mutable objects to avoid errors. Immutables, such as strings, are ok since it almost never matters.

d = "banana"

e = "banana"

print(d is e)


"""
Make sure your list alterations properly consider if the function changes the current list or returns a new one. Read docs!
"""

good_list_handling = []
good_list_handling.append("yay")
good_list_handling = good_list_handling + ["woo"]
good_list_handling += ["niceness"]

print(good_list_handling)


bad_list_handling = ["literally nothing happens"]
bad_list_handling.append(["nope"])
bad_list_handling = bad_list_handling.append("uh-uh")

bad_list_handling = [] #Have to reassign or next line causes error
bad_list_handling + ["absolutely not"] 
#bad_list_handling = bad_list_handling + "hell no" #Error!


print(bad_list_handling)


good_list_handling.sort()
print(good_list_handling)

#Or

new_list = sorted(good_list_handling)
print(new_list)





