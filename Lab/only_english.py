def only_english(text):
    only_eng = ""
    if not isinstance(text, str):
         return "Invalid"

    for letter in text:
            if ("A" <= letter <= "Z") or ("a" <= letter <= "z"):
                only_eng += letter
    if len(only_eng) < 1:
         return ""
    else:
         return only_eng

print(only_english("niwadji_Ajad"))