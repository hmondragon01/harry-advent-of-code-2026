# linkded list
class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

# roygbv
node1 = Node('r')
node2 = Node('o')
node3 = Node('y')
node4 = Node('g')
node5 = Node('b')
node6 = Node('v')

# make it cyclical
node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5
node5.next = node6
node6.next = node1

# parse file
file = open('input.txt','r')
input_list = file.read()

cursor = node1
distance = 0

# rybryb
# rrbbyy -> 32
# 6(r) + 6(r) + 4(b) + 6(b) + 4(y) + 6(y) = 32

# starting one first, look for all of its duplicates
# next move forward 5 (back one), see if there are any of them
# loop till we are back on the first

# (6 * r) + ((6 * v) - 1) + ((6 * b) - 1) + ((6 * g) - 1) + ((6 * y) - 1) + ((6 * o) - 1)

# (6 * len) - (6- 1)

# (char_num * len) - (char_num - 1)

# dict to get char num
# len self explanatory

answer = (6 * len(input_list)) - 5

print(answer)

file.close()