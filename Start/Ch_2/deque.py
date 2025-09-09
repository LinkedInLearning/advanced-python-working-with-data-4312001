# deque objects are like double-ended queues

import collections
import string

#Los deques son buenos para añadir y quitar elementos de la cola o del principio con append() y appendleft(). y quitarlos con pop() y popleft().

# TODO: initialize a deque with lowercase letters
lower_deque = collections.deque(string.ascii_lowercase)
upper_deque = collections.deque(string.ascii_uppercase)
letters = lower_deque + upper_deque
print(letters)

# TODO: deques support the len() function
print("Lower count: " + str(len(lower_deque)))
print("Upper count: " + str(len(upper_deque)))
print("Total count: " + str(len(letters)))

# TODO: deques can be iterated over
for l in letters:
    print(l)

# TODO: manipulate items from either end
letters.pop() 
print(letters)
letters.popleft()
print(letters)
letters.append(2)
print(letters)
letters.appendleft(1)
print(letters)

# TODO: use an index to get a particular item
print("-------------------------------")
print(letters)
letters.rotate(1) #El ultimo se mueve al principio
print(letters)
