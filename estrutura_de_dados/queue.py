# A Queue é uma estrutura de dados que é implementada
# em uma linked list

# lib que cria uma linked list 
from queue import Queue
from collections import deque 

# cria uma linked list vazia
q = Queue()

# o put adiciona um elemento no final da linked list 
q.put(1)
q.put(2)
q.put(3)

# o get remove e retorna o primeiro elemento da linked list 
print(q.get())
print(q.get())
print(q.get())