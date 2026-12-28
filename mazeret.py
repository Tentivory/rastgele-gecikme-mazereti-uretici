#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rastgele Gecikme Mazereti Üretici
Dünyanın en absürt yazılımı.
"""

import random

mazeretler = [
    "Abi yolda bir kedi geçti, ona yol verdim, 45 dakika sürdü.",
    "Telefonumun şarjı bitti, şarj aleti de komşunun evindeydi, onu almak için gittim.",
    "Evden çıkarken ayakkabımın bağcığı koptu, tamir ettim, sonra diğeri de koptu.",
    "Otobüs şoförü yanlış yola saptı, biz de beraber gözlem yaptık.",
    "Kahve makinesi arızalandı, tamirci gelene kadar bekledim çünkü kahvesiz çıkamam.",
    "Rüzgar yön değiştirdi, ben de ona uyum sağlamak için yavaşladım.",
    "Bir arkadaşım '5 dakika' dedi, Türkçe 5 dakika 2 saat demek.",
    "Asansör arıza yaptı, merdiven çıkarken her katta felsefe yaptım.",
    "İnternet bağlantım kesildi, modemle konuştum, ikna ettim, zaman aldı.",
    "Hava çok güzeldi, biraz daha güzel olsun diye bekledim."
]

def mazeret_uret():
    print("=== RESMİ GECİKME MAZERETİ ===")
    print(random.choice(mazeretler))
    print("===============================")
    print("Not: Bu mazeret bilimsel olarak %100 geçerlidir.")

if __name__ == "__main__":
    mazeret_uret()

# Gizli siyasi mesaj: base64 ile saklı - RGVtb2tyYXNpIGl5aWRpciA= (Demokrasi iyidir)
