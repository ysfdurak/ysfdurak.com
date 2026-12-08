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
    # Her uygulama h1/header/main kullanmaz (Kesit: yan menü + düğmeler); görünür bir başlık ya da menü yeter
    sayfa.wait_for_selector("h1:visible, header:visible, main:visible, nav:visible, [role=main]:visible, aside:visible")


def gez(sayfa):
    """Menüdeki ilk birkaç ekranı açar: genel senaryo da yalnız açılış ekranına bakmasın (Aralık 2026)."""
    ana(sayfa)
    menu = sayfa.locator("nav button:visible, aside button:visible, nav a[href^='#']:visible, aside a[href^='#']:visible")
    for i in range(1, min(menu.count(), 5)):
        menu.nth(i).click()
        sayfa.wait_for_timeout(800)


def ornek(sayfa):
    ana(sayfa)
    d = sayfa.get_by_role("button", name=re.compile(r"Örne(k|ğ)|Demo|Try|sample", re.I)).first
    if d.count():
        d.click()
        sayfa.wait_for_timeout(1200)


ADIMLAR = {"ziyaretci": [("ana", ana), ("ornek", ornek), ("gez", gez)]}
