from collections import deque, Counter
import heapq

#1 Majority Element
def majority_element(nums):
    count = 0
    candidate = None

    for num in nums:
        if count == 0:
            candidate = num
        count += (1 if num == candidate else -1)

    return candidate

#2 Middle of the Linked List
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow

#3 Sort a Stack
def sort_stack(stack):
    temp_stack = []

    while stack:
        tmp = stack.pop()


        while temp_stack and temp_stack[-1] > tmp:
            stack.append(temp_stack.pop())

        temp_stack.append(tmp)

    while temp_stack:
        stack.append(temp_stack.pop())

    return stack

#4 Implement Stack using Queues
class MyStack:
    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, x: int) -> None:
        self.q2.append(x)
        while self.q1:
            self.q2.append(self.q1.popleft())
        self.q1, self.q2 = self.q2, self.q1

    def pop(self) -> int:
        return self.q1.popleft()

    def top(self) -> int:
        return self.q1[0]

    def empty(self) -> bool:
        return not self.q1

#5 Isomorphic Strings
def is_isomorphic(s: str, t: str) -> bool:
    map_s_to_t = {}
    map_t_to_s = {}

    for char_s, char_t in zip(s, t):
        if (char_s in map_s_to_t and map_s_to_t[char_s] != char_t) or \
                (char_t in map_t_to_s and map_t_to_s[char_t] != char_s):
            return False

        map_s_to_t[char_s] = char_t
        map_t_to_s[char_t] = char_s

    return True

#6 In-order Traversal of BST iteratively
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def inorder_traversal(root):
    result = []
    stack = []
    current = root

    while current or stack:
        while current:
            stack.append(current)
            current = current.left

        current = stack.pop()
        result.append(current.val)
        current = current.right

    return result

#7 Top K Frequent Elements
def top_k_frequent(nums, k):
    count = Counter(nums)
    min_heap = []

    for num, freq in count.items():
        heapq.heappush(min_heap, (freq, num))
        if len(min_heap) > k:
            heapq.heappop(min_heap)

    return [pair[1] for pair in min_heap]



if __name__ == '__main__':

    print("1. Majority Element:")
    print(f"Вход: [2,2,1,1,1,2,2]  Выход: {majority_element([2,2,1,1,1,2,2])}\n")

    print("3. Sort a Stack:")
    stk = [34, 3, 31, 98, 92, 23]
    print(f"Входной стек: {stk}")
    print(f"Отсортированный: {sort_stack(stk)} ")

    print("4. Stack using Queues:")
    my_stack = MyStack()
    my_stack.push(1)
    my_stack.push(2)
    print(f"Положили 1, затем 2. Верхний элемент (top): {my_stack.top()}")
    print(f"Извлекли (pop): {my_stack.pop()},  {my_stack.empty()}\n")

    print("5. Isomorphic Strings:")
    print(f"Вход: 'egg', 'add'  Выход: {is_isomorphic('egg', 'add')}")
    print(f"Вход: 'foo', 'bar'  Выход: {is_isomorphic('foo', 'bar')}\n")

    print("7. Top K Frequent Elements:")
    print(f"Вход: nums=[1,1,1,2,2,3], k=2  Выход: {top_k_frequent([1,1,1,2,2,3], 2)}")