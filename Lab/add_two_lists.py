def add_lists(x, y):
    distance = abs(len(x) - len(y))
    if len(x) < len(y):
        x = x + [0] * distance
    else:
        y = y + [0] * distance