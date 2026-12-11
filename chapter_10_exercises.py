"""
Chapter 10 exercises
"""

import random
import bisect

"""
Exercise 1
"""
def nested_sum(list_of_list_of_num):
    sum = 0
    for list in list_of_list_of_num:
        for num in list:
            sum += num
    return sum


nums = [[1,2],[3],[4,5,6]]
#print(nested_sum(nums))


"""
Exercise 2
"""

def cumsum(num_list):
    cum_sum = []
    sum = 0

    for num in num_list:
        sum += num
        cum_sum.append(sum)

    return cum_sum

#print(cumsum([1,2,3]))


"""
Exercise 3
"""

def middle(list):
    return list[1:-1]

#print(middle([1,2,3,4]))


"""
Exercise 4
"""

def chop(list):
    del list[0]
    del list[len(list)-1]

chopped_list = [1,2,3,4]
chop(chopped_list)

#print(chop([1,2,3,4]))
#print(chopped_list)


"""
Exercise 5
"""

def is_sorted(list):
    prev = list[0]
    for item in list:
        if item is not list[0]:
            #print(item)
            if item < prev:
                return False
    return True

#print(is_sorted([1,2,3,4]))
#print(is_sorted([2,1,4,3]))

#Or

def is_sorted_alt(list):
    sorted_list = sorted(list)
    for i in range(len(list)):
        if list[i] != sorted_list[i]:
            return False
    return True

#print(is_sorted_alt([1,2,3,4]))
#print(is_sorted_alt([2,1,4,3]))


"""
Exercise 6

Must check if each letter is present and for the same amount of times.
"""

def is_anagram(first_string, second_string):
    if len(first_string) != len(second_string):
        return False

    first_list = sorted(list(first_string))
    second_list = sorted(list(second_string))

    for i in range(len(first_list)):
        if first_list[i] != second_list[i]:
            return False

    return True

    
#print(sorted(list("word")))
#print(is_anagram("word", "dorw"))
#print(is_anagram("uh", "dorw"))
#print(is_anagram("wooord", "dorrrw"))


"""
Exercise 7
"""

def has_duplicates(list):
    check_list = sorted(list)

    for i in range(len(check_list)):
        if i > 0:
            if check_list[i] == check_list[i-1]:
                return True
            
    return False

#print(has_duplicates([1,2,3,3]))
#print(has_duplicates([1,2,1,3]))
#print(has_duplicates([1,2,3,4]))


"""
Exercise 8
"""

def same_bday_estimate(num_people):
    list_bdays = []

    for i in range(num_people):
        bday = random.randint(1,365)
        list_bdays.append(bday)




"""
Exercise 9

Append is quicker and plus is longer. Every time you add a new element using the plus method, the current words list needs to be called and assigned along with the new word. It gets worse as the list gets big. 
"""


def words_list_append():
    words_list = []

    word_txt = open("words.txt")
    for line in word_txt:
        line = word_txt.readline()
        word = "".join(line.split())

        words_list.append(word)
        #print(word)
    
    return words_list

#print(words_list_append())
#print(len(words_list_append()))


def words_list_plus():
    words_list = []

    word_txt = open("words.txt")
    for line in word_txt:
        line = word_txt.readline()
        word = "".join(line.split())

        words_list = words_list + [word]
        #print(word)
    
    return words_list

#print(words_list_plus())
#print(len(words_list_plus())


"""
Exercise 10
"""

def in_bisect(sorted_list, target, index):
    if target == sorted_list[index]:
        return True
    elif target > sorted_list[len(sorted_list)//2]:
        in_bisect(sorted_list, target, index//2)
    elif target < sorted_list[len(sorted_list)//2]:
        pass


bisect_test = [1,2,3,4]
print(bisect.bisect_left(bisect_test, 2))
print(bisect_test)



