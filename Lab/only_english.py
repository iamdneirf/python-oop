def only_english(text):
    only_eng = ""
    for letter in text:
            if ("A" <= letter <= "Z") or ("a" <= letter <= "z"):
                only_eng += letter
    if len(only_eng) < 1:
         return ""
    else:
         return only_eng

print(only_english("niwadji_Ajad"))