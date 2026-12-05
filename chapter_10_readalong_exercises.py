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

num_string_list = num_list + string_list #Concat more elements
double_num_list = num_list * 2 #Repeat

#print(num_string_list)
#print(double_num_list)

#print(string_list[:])
#print(string_list[::-1])
#print(string_list[1:])
#print(string_list[:2])
#print(string_list[:-1])


string_list[1:2] = ["OF", "STRINGS"]
string_list.append("AWESOME")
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
#print(string_list.pop(1))
del string_list[1]

string_list.remove("OF")

print(string_list)

