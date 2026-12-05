fin = open("words.txt")
"""
line = fin.readline()
word = line.strip()

print(word)

line = fin.readline()
word = line.strip()

print(word)


for line in fin:
    word = line.strip()
    print(word)
"""

def twenty_only():
    for line in fin:
        line = fin.readline()
        word = "".join(line.split())
        if len(word) > 20:
            print(word)

#twenty_only()

def has_no_e(word):
    if "e" in word or "E" in word:
        return False
    else:
        return True

#print(has_no_e("Elf"))
#print(has_no_e("Glyph"))


def print_words_no_e():
    count = 0
    no_e_count = 0

    for line in fin:
        line = fin.readline()
        word = "".join(line.split())

        count += 1

        if has_no_e(word):
            no_e_count += 1
            print(word)
    print(f"Percentage of no 'e' words: {no_e_count/count}")

#print_words_no_e()


#This is case sensitive. Can use functions like .lower() to make it not case sensitive
def avoids(word, letters):
    no_forbidden_letters = True

    for letter in letters:
        if letter in word:
            #print(word, letter)
            no_forbidden_letters = False

    return no_forbidden_letters
    

#print(avoids("Entropy", "akl"))
#print(avoids("Serendipity", "S"))

def user_avoids():
    forbidden_letters = input("Input a string of forbidden letters.")

    count = 0

    for line in fin:
        line = fin.readline()
        word = "".join(line.split())

        if avoids(word, forbidden_letters):
            count += 1

    print(f"There are {count} words without those letters.")


#user_avoids() #aeiou results in 65 words. Pretty good, I'd say.

def uses_only(word, letters):
    uses_only = True

    for letter in word:
        if letter not in letters:
            #print(word, letter)
            uses_only = False

    return uses_only

#print("e" in "eucalyptus") #True
#print("e" not in "eucalyptus") #False


#print(uses_only("ice","eci")) #True
#print(uses_only("iceice","eci")) #True
#print(uses_only("icevice","eci")) #False
#print(uses_only("everest","eci")) #False
#print(uses_only("fractal","eci")) #False


def uses_all(word, letters):
    uses_all = True
    
    for letter in letters:
        if letter not in word:
            #print(word, letter)
            uses_all = False

    return uses_all


#print(uses_all("ice","eci"))
#print(uses_all("icevice","eci"))
#print(uses_all("everest","eci"))
#print(uses_all("fractal","eci"))


"""
Oh, I could've just used indices. Whoops.
"""
def is_abecedarian(word):
    alphabetical_tracker = ord("a")

    for letter in word:
        #print(alphabetical_tracker, ord(letter))
        if ord(letter) < alphabetical_tracker:
            return False
        else:
            alphabetical_tracker = ord(letter)

    return True


#print(is_abecedarian("army"))
#print(is_abecedarian("aabc"))

def is_abecedarian_alt(word):
    alphabetical_tracker = word[0] #Previous letter

    for letter in word:
        if letter < alphabetical_tracker: #if curr_letter >= prev_letter : prev_letter = curr_letter
            return False
        else:
            alphabetical_tracker = letter

    return True

#print(is_abecedarian_alt("army"))
#print(is_abecedarian_alt("aabc"))


def is_abecedarian_alt_2(word):
    alphabetical_tracker = word[0] #Previous letter

    for letter in word:
        if letter >= alphabetical_tracker: #if curr_letter >= prev_letter : prev_letter = curr_letter
            alphabetical_tracker = letter
        else:
            return False

    return True

#print(is_abecedarian_alt_2("army"))
#print(is_abecedarian_alt_2("aabc"))
#print(is_abecedarian_alt_2("ice"))


def check_alphabetical():
    count = 0

    for line in fin:
        line = fin.readline()
        word = "".join(line.split())

        if is_abecedarian(word):
            count += 1
            print(word)

    return count

#print(check_alphabetical())


"""
Second half of exercises
"""

"""
for line in fin:
        line = fin.readline()
        word = "".join(line.split())
"""
word_list = []
for line in fin:
        line = fin.readline()
        word = "".join(line.split())
        word_list.append(word)


#print(word_list[0])

#Check if word has 3 consectutive letters
#Check if letter has 3 consecutive repeats + Check if this happens 3 times


def count_three_repeat(word):
    count = 0
    for i in range(len(word)):
        if i - 2 >= 0:
            if word[i] == word[i-1] == word[i-2]:
                count += 1
    return count

#print(count_three_repeat("Butt"))
#print(count_three_repeat("Buttt"))
#print(count_three_repeat("Buuuttt"))
#print(count_three_repeat("Bbbuuuttt"))

def find_three_solution(word_list):
    solution_words = []

    for i in range(len(word_list)):
        #print(word_list[i])
        if count_three_repeat(word_list[i]) >= 3:
            solution_words.append(word_list[i])

    return solution_words


#print(find_three_solution(["But", "Buttt", "Buuuttt", "bbbuuuttt", "bbbuuttt"]))
#print(find_three_solution(word_list)) #Nothing lol

#Six digit mathematically or string wise? You can use z-fill for the latter.
def check_six(six_digit_number):
    four_digit = str(six_digit_number)[2:]
    five_digit = str(six_digit_number + 1)[1:]

    if six_digit_number >= 100000:
        if four_digit == four_digit[::-1] and five_digit == five_digit[::-1] and str(six_digit_number) == str(six_digit_number)[::-1]: print(f"Solution: {six_digit_number}")


def text_all_six():
    count = 000000

    for i in range(1000000):
        check_six(count)
        count += 1

#text_all_six()


#Let's check if reverse age. Also, let's check if an age is reversible 8 times.
def is_reverse_age(first_age, second_age):
    if first_age.zfill(2)[::-1] == second_age:
        return True
    else:
        return False



def reverse_age(age):
    return age.zfill(2)[::-1]


#print(reverse_age("30"))


#print(is_reverse_age("1", "10"))
#print(is_reverse_age("69", "96"))
#print(is_reverse_age("37", "72"))

#From each age 1->100, check if age can be reversed 8 times
"""
First age should not be greater than second.
They should have the same age differnce eight times.

It might be easier to have every age instance and check as time goes on. Count for 8.

E.g.
1-99
02 20
03 21 nah
11 29 nah
12 30 nah etc.

"""

"""
def solve_reverse_eight():
    for i in range(1,99):
        first_age = str(i)
        for j in range(1,99):
            second_age = str(j)
            if is_reverse_age(first_age, second_age):
                print(first_age, second_age)


solve_reverse_eight()
"""

def solve_reverse_eight():
    for i in range(1,99):
        first_age = str(i)
        second_age = reverse_age(first_age)

        print(f"First age: {int(first_age)}, Second age: {int(second_age)}: {int(first_age) <= int(second_age)}")
        if int(first_age) <= int(second_age):
            #print("Yah")
            print(first_age, second_age)

#solve_reverse_eight()


#def count_reverse_eight(first_age, second_age):
    #count = 0
    



#def solve_reverse_age():
    #pass
    #for i in range(100):
        #print(str(i).zfill(2))


#solve_reverse_age()

