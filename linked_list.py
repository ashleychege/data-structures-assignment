#Part 2:Create a class Node with attributes data and next
class Node:
    #constructor
    def __init__(self, data = None):
        #Instantiating Variables
        self.data = data
        self.next = None

#Creating 3nodes manually
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

#link the nodes
node1.next = node2
node2.next = node3

#print their values by traversing
current_node = node1
while current_node is not None:
    print(current_node.data)
    current_node = current_node.next

#Part 3:Simple Linked List
    class Node:
        def __init__(self, data = None):
            self.data = data
            self.next = None

    class LinkedList:
        def __init__(self):
            self.head = None

        #Add a new mode
        def append(self, data):
            new_node = Node(data)

            if self.head is None:
                self.head = new_node
                return

            current_node = self.head

            while current_node.next is not None:
                current_node = current_node.next

            current_node.next = new_node
        #display Method
        def display(self):
            current_node = self.head

            while current_node is not None:
                print(current_node.data)
                current_node = current_node.next

        #search method
        def search(self, data):
            current_node = self.head

            while current_node is not None:
                if current_node.data == data:
                    return current_node

                current_node = current_node.next

                return None


#Run
my_list = LinkedList()

my_list.append("apple")
my_list.append("orange")
my_list.append("banana")

print("Linked list:")
my_list.display()

print("Search banana:")
result = my_list.search("banana")

if result:
    print("Result:")
else:
    print("Result: None")

