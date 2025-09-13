from collections import Counter
import re
import matplotlib.pyplot as plt


def kelime_analizi(metin):
    metin = metin.lower()
    #noktalama isaretlerini kaldirmak
    metin = re.sub(r'[^\w\s]', '', metin)
    kelimeler = metin.split()


    kelime_numaralari = Counter(kelimeler)
    en_cok = kelime_numaralari.most_common(10) #en cok gecen 10 kelime.

    kelimelerGrafik, sayilar = zip(*en_cok)
    plt.bar(kelimelerGrafik, sayilar)
    plt.show()

    return en_cok

if __name__ == "__main__":
    kullaniciGirisi = input("Analiz edilecek metini giriniz : ")
    print(kelime_analizi(kullaniciGirisi))

