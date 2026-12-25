def count_chars(words, chars):
    chars = chars.lower()
    return [sum(letter in chars for letter in word.lower()) for word in words]

print(count_chars(["aaabbbccc","aabbcc","abb"],'b'))