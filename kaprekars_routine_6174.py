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

   

else:
    print("Invalid")