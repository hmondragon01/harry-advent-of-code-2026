class Node:
  def __init__(self, data):
    self.data = data
    self.next = None


def traverseAndPrint(head):
  currentNode = head
  i = 0
  while currentNode:
    i = i + 1
    print(currentNode.data, end=" -> ")
    currentNode = currentNode.next

    if i > 20:
        break


# roygbv
node1 = Node('r')
node2 = Node('o')
node3 = Node('y')
node4 = Node('g')
node5 = Node('b')
node6 = Node('v')

node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5
node5.next = node6
node6.next = node1

traverseAndPrint(node1)