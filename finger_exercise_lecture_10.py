# Finger Exercise Lecture 10
# Implement the function that meets the specifications below:

def all_true(n, Lf):
    """ n is an int
        Lf is a list of functions that take in an int and return a Boolean
    Returns True if each and every function in Lf returns True when called 
    with n as a parameter. Otherwise returns False. 
    """
    # Your code here
    for function in Lf:
        if not function(n):
            return False
    return True

# Examples:    
# all_true() # prints 6
def is_positive(n):
    return n > 0

def is_even(n):
    return n % 2 == 0

print(all_true(4, [is_positive, is_even]))  # True
print(all_true(3, [is_positive, is_even]))  # False
print(all_true(-2, [is_positive, is_even])) # False