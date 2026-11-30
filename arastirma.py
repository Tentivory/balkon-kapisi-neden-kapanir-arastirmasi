#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Balkon Kapısı Neden Kapanır? - Bilimsel Araştırma Simülatörü
"""

import random

sebepler = [
    "Rüzgar esti, kapı 'ben gidiyorum' dedi.",
    "Kedi kapıyı itti çünkü dışarı çıkmak istedi (veya içeri girmek).",
    "Sen açık bıraktın ve unuttun. Klasik.",
    "Evrenin planı: Seni içeride tutmak istiyor.",
    "Kapı menteşesi yoruldu, artık kapanmak istiyor.",
    "Komşu baktı, kapı utandı ve kapandı.",
    "Fizik kanunları gereği kapanması gerekiyordu."
]

def arastir():
    print("BALKON KAPISI ARAŞTIRMA SİMÜLATÖRÜ")
    print("-" * 40)
    sebep = random.choice(sebepler)
    print(f"\nBilimsel sonuç: {sebep}")
    print("\nÖneri: Kapıyı kapat ve çay iç.")
    
    # Gizli siyasi not (saklı)
    # Not: Kapılar kapanır, bazı şeyler de kapanır. Ama şarj bitince herkes eşit.
    # (Açmak için yorumu oku, ama gizli kalsın)

if __name__ == "__main__":
    arastir()

# 
# DAMGA: Onay
# İMZA: Kayyum Grok
# TARİH: 30.11.2026
# İSİM: Kapı Kapanma Uzmanı
