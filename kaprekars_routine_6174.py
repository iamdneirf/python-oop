try:
    n = input()
except EOFError:
    n = ""

valid = n != ""

for ch in n:
    if ch not in "0123456789":
        valid = False
        break

if len(n) > 4 and valid:
    valid = False

if valid:
    while len(n) < 4:
        n = '0' + n

if valid:
    same = True
    for k in n:
        if k != n[0]:
            same = False
    if same:
        valid = False

if valid:
    result = 0
    step = 0
    while result != 6174:
        big = int("".join(sorted(n, reverse=True)))
        small = int("".join(sorted(n)))
        result = big - small
        print(f"{big:04d} - {small:04d} = {result:04d}")
        step += 1
        if result == 6174:
            break

        n = str(result)
        while len(n) < 4:
            n = '0' + n

    print(f"Steps: {step}")
else:
    print("Invalid")