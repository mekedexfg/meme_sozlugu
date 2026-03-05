meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "F": "Özellikle oyunlarda kullanılan ölünce onu anmak için kullandığımız harf",
            "W": "Özellikle oyunlarda kullanılan bir kişinin çok iyi bir şey yaptığını anlatan harf",
            "EZ": "Özellikle oyunlarda kullanılan bir şeyi yenince onunla dalga geçmek için yazılan şey",
            "L": "Özellikle oyunlarda kullanılan bir kişiyi kötüleek için kullanılan harf",
            
            }
word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ")
if word in meme_dict.keys():
   print(meme_dict[word])
else:
    print("Bu kelime bulunamadı!")
