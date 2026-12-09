"""
Chapter 10 exercises
"""

import random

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
"""
