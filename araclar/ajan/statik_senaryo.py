"""Statik araçlar için genel ajan senaryosu (araclar/ajan, statik-ajan.yml).

Statik sitelerin rolü, girişi ve sunucusu yok: ajan sayfayı açar, varsa "örnek" düğmesine basar ve ana ekranda
gezgin, telefon ve dosya personalarını dener. Projeye özgü ekranlar gerekiyorsa proje kendi tests/yuk/senaryo.py
dosyasını yazar; bu genel senaryo yalnız başlangıç kapsamıdır.
"""
import re

ROLLER = {"ziyaretci": 1}
ADRES = {}


def basla(sayfa, adres, rol):
    ADRES[id(sayfa)] = adres
    sayfa.goto(adres)
    sayfa.wait_for_selector("body")


def ana(sayfa):
    sayfa.goto(ADRES[id(sayfa)])
    sayfa.wait_for_selector("h1, header, main")


def ornek(sayfa):
    ana(sayfa)
    d = sayfa.get_by_role("button", name=re.compile(r"Örne(k|ğ)|Demo|Try|sample", re.I)).first
    if d.count():
        d.click()
        sayfa.wait_for_timeout(1200)


ADIMLAR = {"ziyaretci": [("ana", ana), ("ornek", ornek)]}
