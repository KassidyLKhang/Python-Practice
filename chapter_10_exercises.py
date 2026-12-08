"""
Chapter 10 exercises
"""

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
print(nested_sum(nums))

