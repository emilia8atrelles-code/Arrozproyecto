meme_dict = {
            "RAR": "palabra usada en ytphs que le da vibra",
            "Arroz": "algo que se come",
            "lul":"luna modo SOS",
            "Agua de uwu":"una agua... pero de uwu",
            "SOS":"le sabe a la grasa y se usa para hacer que estas RAR",
            }

word = input("escribe una palabra")

if word in meme_dict.keys():

    # ¿Qué debemos hacer si se encuentra la palabra?
    print(meme_dict[word])

else:
    
    # ¿Qué hacer si no se encuentra la palabra?
    print("yo tampoco se, pero puedo trabajar en eso")
