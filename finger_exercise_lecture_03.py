# Finger Exercise Lecture 3
"""
Assume you are given a positive integer variable named N.
Write a piece of Python code that prints hello world on separate lines, N times.
You can use either a while loop or a for loop.
"""

N = int(input("Please provide an integer value for variable N: "))
while N > 0:
    print('hello world')
    N -= 1