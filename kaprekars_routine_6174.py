try:
    n = input()
except EOFError:
    n = ""

valid = n != ""

if len(n) > 4:
    print("Invalid")

while len(n) < 4:
    n = '0' + n

for ch in n:
    if ch not in "0123456789":
        valid = False
        break
if valid:
    result = 0

   

else:
    print("Invalid")