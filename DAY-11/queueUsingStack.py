class Queue:
    st1 = []
    st2 = []
    top1 = -1
    top2 = -1
    def push(self,st,val):
        self.st.append(val)
    def pop(self):
        return self
    def enqueue(slef,val):






# class QueueUsingStacks:
# 	"""A queue implemented using two stacks (lists).

# 	Enqueue is O(1). Dequeue and peek are amortized O(1).
# 	"""

# 	def __init__(self):
# 		self._in_stack = []
# 		self._out_stack = []

# 	def enqueue(self, value):
# 		"""Add value to the end of the queue."""
# 		self._in_stack.append(value)

# 	def _transfer(self):
# 		"""Move elements from in-stack to out-stack if needed."""
# 		if not self._out_stack:
# 			while self._in_stack:
# 				self._out_stack.append(self._in_stack.pop())

# 	def dequeue(self):
# 		"""Remove and return the front element. Raises IndexError if empty."""
# 		self._transfer()
# 		if not self._out_stack:
# 			raise IndexError("dequeue from empty queue")
# 		return self._out_stack.pop()

# 	def peek(self):
# 		"""Return the front element without removing it. Raises IndexError if empty."""
# 		self._transfer()
# 		if not self._out_stack:
# 			raise IndexError("peek from empty queue")
# 		return self._out_stack[-1]

# 	def is_empty(self):
# 		"""Return True if the queue is empty."""
# 		return not (self._in_stack or self._out_stack)

# 	def size(self):
# 		"""Return number of elements in the queue."""
# 		return len(self._in_stack) + len(self._out_stack)


# if __name__ == '__main__':
# 	q = QueueUsingStacks()
# 	for i in range(1, 6):
# 		q.enqueue(i)
# 	print('size:', q.size())
# 	print('peek:', q.peek())
# 	while not q.is_empty():
# 		print('dequeue:', q.dequeue())

