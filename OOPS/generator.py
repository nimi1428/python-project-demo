# Q-> Why Use Generators Instead of Iterators?
# Less code: simpler than writing a full iterator class.
# Memory efficient: produces values on-the-fly, doesn’t store all items.
# Lazy evaluation: useful for large datasets or infinite sequences.

def my_numbers(limit):
    num = 0
    while num < limit:
        num += 1
        yield num  # Yield produces the next number one at a time

# Using the generator
numbers = my_numbers(5)

for n in numbers:
    print(n)

# Explanation------

# my_numbers(limit) is a generator function.
# yield returns a value but remembers where it left off for the next call.
# No need to implement __iter__() or __next__().
# Works perfectly in for loops, just like iterators.