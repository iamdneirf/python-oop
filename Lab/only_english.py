def only_english(text):
    only_eng = ""
    for letter in text:
            if ((letter in "A-Z") and (letter in "a-z")):
                only_eng.append(letter)
    if len(only_eng) < 1:
         return ""
    else:
         return only_eng

print(only_english("hello,World"))