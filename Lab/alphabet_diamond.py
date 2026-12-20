try:
    s = input()
except EOFError:
    s = ""

if len(s) != 1 or not ("A" <= s.upper() <= "Z"):
    print("Invalid")
else:
    n = ord(s.upper()) - ord("A") + 1

    for i in range(2 * n - 1):
        d = abs(n - 1 - i)
        k = n - 1 - d
        ch = chr(ord("A") + k)

        if k == 0:
            print(" " * d + ch)
        else:
            print(" " * d + ch + " " * (2 * k - 1) + ch)