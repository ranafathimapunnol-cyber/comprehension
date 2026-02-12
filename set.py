# {expression for item in iterable if condition}

nums = {1, 2, 3, 4, 5}
squares = {x*x for x in nums}
print(squares)   # {1, 4, 9, 16,  25}
even_squares = {x*x for x in nums if x % 2 == 0}
print(even_squares)   # {4, 16} 
