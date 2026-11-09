# ==============================================================================
# Task 3: Priority Queue Implementation in Python
# ==============================================================================
# Problem Description:
# Implement a Priority Queue.
#
# Concept:
# A Priority Queue is an abstract data structure where every element has an
# associated "priority". Elements with higher priority are dequeued (served)
# before elements with lower priority.
#
# Standard AI / Algorithm Convention:
# Lower numeric value indicates higher priority (e.g., Priority 1 > Priority 5).
# This matches how algorithms like Uniform Cost Search and A* prioritize lower cost.
# ==============================================================================

class PriorityQueue:
    """
    A simple list-based implementation of a Priority Queue.
    Stores elements as tuples: (item, priority).
    """
    def __init__(self):
        # Internal list to hold the queue items
        self.queue = []

    def is_empty(self):
        """
        Check if the queue is empty.
        Returns True if empty, False otherwise.
        """
        return len(self.queue) == 0

    def size(self):
        """
        Returns the total number of items currently in the queue.
        """
        return len(self.queue)

    def enqueue(self, item, priority):
        """
        Insert an item into the priority queue along with its priority score.
        
        Parameters:
            item: The data or node to store.
            priority (int/float): Priority value (smaller number = higher priority).
        """
        # Append the new element as a tuple: (item, priority)
        self.queue.append((item, priority))
        print(f"[ENQUEUE] Added: '{item}' with Priority: {priority}")

    def dequeue(self):
        """
        Removes and returns the item with the highest priority (lowest numerical value).
        
        Logic / Algorithm:
        1. Check if the queue is empty.
        2. Iterate through all items in the list to find the index with minimum priority number.
        3. Remove and return that element using pop(index).
        """
        if self.is_empty():
            print("[WARNING] Cannot dequeue from an empty queue!")
            return None

        # Start by assuming the first item has the highest priority (index 0)
        highest_priority_index = 0
        
        # Loop through the queue to find the item with the minimum priority value
        for i in range(1, len(self.queue)):
            # self.queue[i][1] accesses the 'priority' of the i-th item
            if self.queue[i][1] < self.queue[highest_priority_index][1]:
                highest_priority_index = i

        # Remove the item with the highest priority from the queue
        item, priority = self.queue.pop(highest_priority_index)
        print(f"[DEQUEUE] Removed: '{item}' (Priority: {priority})")
        return item

    def peek(self):
        """
        Returns the item with the highest priority WITHOUT removing it.
        """
        if self.is_empty():
            return None

        # Find the item with minimum priority number
        highest_priority_index = 0
        for i in range(1, len(self.queue)):
            if self.queue[i][1] < self.queue[highest_priority_index][1]:
                highest_priority_index = i

        item, priority = self.queue[highest_priority_index]
        return item, priority

    def display(self):
        """
        Prints all current items in the queue and their priorities.
        """
        if self.is_empty():
            print("Queue is empty: []")
        else:
            print("Current Queue Contents:")
            for item, priority in self.queue:
                print(f"  - Item: {item:<12} | Priority: {priority}")
        print()


# ==============================================================================
# Main Demonstration
# ==============================================================================
if __name__ == "__main__":
    print("================ TASK 3: PRIORITY QUEUE IMPLEMENTATION ================\n")

    # 1. Create a new Priority Queue instance
    pq = PriorityQueue()

    # 2. Add elements with different priorities
    # Remember: Lower number = Higher priority
    print("--- 1. Enqueueing Items ---")
    pq.enqueue("Patient C", priority=3)
    pq.enqueue("Patient A (Critical)", priority=1)
    pq.enqueue("Patient D", priority=4)
    pq.enqueue("Patient B (Urgent)", priority=2)
    print()

    # 3. Display queue contents
    pq.display()

    # 4. Peek at the highest-priority item
    highest_item, prio = pq.peek()
    print(f"Peek at next to serve: '{highest_item}' with priority {prio}\n")

    # 5. Dequeue elements one by one (should come out in priority order 1 -> 2 -> 3 -> 4)
    print("--- 2. Dequeueing Items (Processed by Highest Priority) ---")
    while not pq.is_empty():
        pq.dequeue()
    print()

    # 6. Verify queue is now empty
    print(f"Is queue empty now? {pq.is_empty()}")
