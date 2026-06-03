# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 155: The Stack and Queue
# MODULE: Data Vaults | TOPIC: Lists as Data Structures, collections.deque
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# The Stack (LIFO) works like browser history — you revisit pages
# in reverse order. The Queue (FIFO) works like a print queue —
# first document submitted is first to print. Build both from
# scratch, then upgrade the Queue with collections.deque for speed.
#
# 🎯 YOUR MISSION:
# 1) Stack class: push(), pop(), peek(), is_empty(), size()
# 2) Simulate browser back/forward history with the Stack
# 3) Queue class using list (slow — for learning purposes)
# 4) Better Queue using collections.deque (fast O(1) left-pop)
# 5) Simulate a print queue: jobs added, processed in order
# 6) Show the LIFO vs FIFO difference with the same data
#
# 💡 HINT: list.append() is O(1) but list.pop(0) is O(n) — that's why deque wins.
#
# ────────────────────────────────────────────────────
# ✏️  YOUR CODE BELOW:
# ────────────────────────────────────────────────────




# ═══════════════════════════════════════════════════════
# 📖 ANSWER — Only peek after you've genuinely tried!
#
#
#
#
#
# ────────────────────────────────────────────────────
from collections import deque


# ── 1: Stack (LIFO) ──────────────────────────────────
class Stack:
    def __init__(self):
        self._data = []

    def push(self, item):
        self._data.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek at empty stack")
        return self._data[-1]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def __repr__(self):
        return f"Stack({self._data})  ← top"


# ── 2: Browser history simulation ────────────────────
print("=== Browser History (Stack / LIFO) ===")
history = Stack()
forward_stack = Stack()

def navigate(url):
    history.push(url)
    # Clear forward history on new navigation
    while not forward_stack.is_empty():
        forward_stack.pop()
    print(f"  Visited : {url}")

def go_back():
    if history.size() <= 1:
        print("  [No history to go back to]")
        return
    forward_stack.push(history.pop())
    print(f"  Back to : {history.peek()}")

def go_forward():
    if forward_stack.is_empty():
        print("  [Nothing to go forward to]")
        return
    history.push(forward_stack.pop())
    print(f"  Forward : {history.peek()}")

navigate("google.com")
navigate("python.org")
navigate("docs.python.org/3/")
navigate("pypi.org")
go_back()
go_back()
navigate("realpython.com")    # clears forward stack
go_forward()                  # nothing to go forward
print(f"  Current : {history.peek()}")


# ── 3: Slow Queue using list ─────────────────────────
class SlowQueue:
    """Educational — uses list.pop(0) which is O(n)."""
    def __init__(self):
        self._data = []

    def enqueue(self, item):
        self._data.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._data.pop(0)   # O(n) — shifts all elements!

    def front(self):
        return self._data[0]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)


# ── 4: Fast Queue using deque ────────────────────────
class Queue:
    """Production-quality — deque.popleft() is O(1)."""
    def __init__(self):
        self._data = deque()

    def enqueue(self, item):
        self._data.append(item)       # right end

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._data.popleft()   # left end — O(1)

    def front(self):
        return self._data[0]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def __repr__(self):
        return f"Queue(front→ {list(self._data)} ←back)"


# ── 5: Print queue simulation ────────────────────────
print("\n=== Print Queue (Queue / FIFO) ===")
printer = Queue()

jobs = [
    ("Alice",   "Quarterly Report.pdf",  12),
    ("Bob",     "Meeting Notes.docx",     2),
    ("Charlie", "Presentation.pptx",     45),
    ("Alice",   "Invoice #4421.pdf",      1),
    ("Dave",    "Source Code Dump.txt",  200),
]

for owner, doc, pages in jobs:
    printer.enqueue((owner, doc, pages))
    print(f"  Queued  : [{owner}] {doc} ({pages}p)")

print(f"\n  Jobs in queue: {printer.size()}")
print()

job_num = 1
while not printer.is_empty():
    owner, doc, pages = printer.dequeue()
    print(f"  Printing #{job_num}: [{owner}] {doc} ({pages}p)")
    job_num += 1


# ── 6: LIFO vs FIFO with same data ───────────────────
print("\n=== LIFO vs FIFO with same input ===")
items = [1, 2, 3, 4, 5]

s = Stack()
q = Queue()
for item in items:
    s.push(item)
    q.enqueue(item)

lifo_out = [s.pop() for _ in range(s.size() + 5) if not s.is_empty()]
fifo_out = [q.dequeue() for _ in range(q.size() + 5) if not q.is_empty()]

print(f"  Input : {items}")
print(f"  Stack (LIFO) output: {lifo_out}")
print(f"  Queue (FIFO) output: {fifo_out}")

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ Stack (LIFO) — last item pushed is first popped; built on list.append / list.pop
# ✅ Queue (FIFO) — first item enqueued is first dequeued; use deque for O(1) popleft
# ✅ deque — collections.deque is a doubly-linked list; O(1) at both ends
# ✅ encapsulation — wrapping a data structure in a class hides implementation details
#
# 🔗 BUILDS ON: Exercise 154 — Word frequency counting (list manipulation)
# 🚀 NEXT: Exercise 156 — The Nested Config
