def count_chars(words, chars):
    if not isinstance(chars, str):
        return [0 for word in words]
    
    chars = chars.lower()
    return [sum(letter in chars for letter in word.lower()) for word in words]

print(count_chars(["aaabbbccc","aabbcc","abb"],'b'))