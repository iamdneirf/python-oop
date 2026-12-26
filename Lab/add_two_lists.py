def add_lists(x, y):
    if (not isinstance(x,list)) or (not isinstance(y,list)):
        return "Invalid"
    
    distance = abs(len(x) - len(y))
    if len(x) < len(y):
        x = x + [0] * distance
    else:
        y = y + [0] * distance

    try:
        result = [n1 + n2 for n1,n2 in zip(x,y)]
    except TypeError:
        return "Invalid"

    return result

print(add_lists([1,5,4],[6,5]))