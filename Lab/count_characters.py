def count_chars(words, chars):
    list_count = []
    chars = chars.lower()

    for word in words:
        count = 0
        for letter in word.lower():
            if letter in chars:
                count += 1
            list_count.append(count)

    return list_count

try:
    print(count_chars(["aaabbbccc","aabbcc","abb"]))
except EOFError:
    pass