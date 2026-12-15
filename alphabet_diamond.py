try:
    s = input()
except EOFError:
    s = ""

if len(s) != 1 or not ("A" <= s.upper() <= "Z"):
    print("Invalid")
else:
    n = ord(s.upper) - ord("A") + 1