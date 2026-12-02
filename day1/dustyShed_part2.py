# all ids are less than 1000, could use big list
count_arr = [0] * 1000
answer = 1

# parse file
file = open('input.txt','r')
input_list = file.readlines()

# fill the array
for i in input_list:
    count_arr[int(i)] = count_arr[int(i)] + 1

# nuke the zeros
for i in range(len(count_arr)):
    if count_arr[i] == 0:
        count_arr[i] = 2024


# construct answer
for i in range(3):

    # find the most common number
    smallest_occurrence = min(count_arr)
    least_common = count_arr.index(smallest_occurrence)

    # muliply the answer by its index
    answer = answer * least_common

    # kill the index
    count_arr[least_common] = 999

print(answer)

file.close