# all ids are less than 1000, could use big list
count_arr = [0] * 1000
answer = 1

# parse file
file = open('input.txt','r')
input_list = file.readlines()

# fill the array
for i in input_list:
    count_arr[int(i)] = count_arr[int(i)] + 1

# construct answer
for i in range(3):

    # find the most common number
    largest_occurrence = max(count_arr)
    most_common = count_arr.index(largest_occurrence)

    # muliply the answer by its index
    answer = answer * most_common

    # kill the index
    count_arr[most_common] = 0

print(answer)

file.close()