class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new_node

    def print_list(self):
        cur = self.head
        while cur:
            print(cur.data)
            cur = cur.next

    def reverse(self):
        prev = None
        cur = self.head

        while cur:
            nxt = cur.next     
            cur.next = prev    
            prev = cur         
            cur = nxt           

        self.head = prev

    def insertion_sort(self):
        sorted_head = None  
        cur = self.head

        while cur:
            nxt = cur.next  

            if sorted_head is None or cur.data <= sorted_head.data:
                cur.next = sorted_head
                sorted_head = cur
            else:
                s = sorted_head
                while s.next and s.next.data < cur.data:
                    s = s.next
                cur.next = s.next
                s.next = cur

            cur = nxt

        self.head = sorted_head

    @staticmethod
    def merge_sorted_lists(list1, list2):
        dummy = Node(0)
        tail = dummy

        a = list1.head
        b = list2.head

        while a and b:
            if a.data <= b.data:
                tail.next = a
                a = a.next
            else:
                tail.next = b
                b = b.next
            tail = tail.next

        if a:
            tail.next = a
        else:
            tail.next = b

        merged = LinkedList()
        merged.head = dummy.next
        return merged


if __name__ == "__main__":

    llist = LinkedList()
    for x in [4, 2, 5, 1, 3]:
        llist.insert_at_end(x)

    print("Початковий список:")
    llist.print_list()

    llist.insertion_sort()
    print("\nВідсортований (insertion sort):")
    llist.print_list()

    llist.reverse()
    print("\nРеверсований список:")
    llist.print_list()

    a = LinkedList()
    for x in [1, 3, 5, 7]:
        a.insert_at_end(x)

    b = LinkedList()
    for x in [2, 4, 6, 8, 9]:
        b.insert_at_end(x)


    merged = LinkedList.merge_sorted_lists(a, b)

    print("\nСписок A:")
    a.print_list()
    print("\nСписок B:")
    b.print_list()
    print("\nMerged (об'єднаний відсортований):")
    merged.print_list()
