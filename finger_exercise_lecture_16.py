# Finger Exercise Lecture 16
# Implement the function that meets the specifications below:
def flatten(L):
    """ 
    L: a list 
    Returns a copy of L, which is a flattened version of L 
    """
    # Your code here
    flattened_list = []
    for element in L:
        if type(element) == list:
            flattened_list.extend(flatten(element))
        else:
            flattened_list.append(element)
    return flattened_list

# Examples:
L = [[1,4,[6],2],[[[3]],2],4,5]
print(flatten(L)) # prints the list [1,4,6,2,3,2,4,5]