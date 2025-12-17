# Iterator: Object that allows sequential access to elements.
# Use: Memory-efficient iteration, uniform access for different iterables, custom iteration logic.
# Where: Large datasets, custom classes, lazy evaluation.
# Needed: To efficiently and consistently loop through items without worrying about indexes or memory.

class MyNumbers:
    def __init__(self, limit):
        self.num = 0        # Keeps track of current number
        self.limit = limit  # Maximum number to iterate up to

    def __iter__(self):
        return self         # Returns the iterator object itself

    def __next__(self):
        if self.num < self.limit:   # Check if we have more numbers
            self.num += 1
            return self.num         # Return the next number
        else:
            raise StopIteration     # End of iteration

