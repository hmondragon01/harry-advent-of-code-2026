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

for char in input_list:

    # BEFORE STARTING we count it move on to the next
    # I kinda hate this, if it starts on the right one, it doesn't count
    distance = distance + 1
    cursor = cursor.next

    # traverse till we find it
    while cursor.data != char:
        distance = distance + 1
        cursor = cursor.next

    #print(f"found it at distance {distance}")

print(distance)

file.close()