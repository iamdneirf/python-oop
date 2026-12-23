def min_number(text):
    number = sorted(text)
    if number[-1] == "0":
            return 0

    if number[0] == "0":        
        for x in range(len(number)):
            if number[x] != "0":
                number[0], number[x] = number[x],number[0]
                break
    return int("".join(number))

try:
    text = input().strip()
    print(min_number(text))
except EOFError:
     pass