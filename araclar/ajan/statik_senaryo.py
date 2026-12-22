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


MENU = "nav button:visible, aside button:visible, nav a[href^='#']:visible, aside a[href^='#']:visible"


def pencere_kapat(sayfa):
    """Kendiliğinden açılan karşılama turu gibi pencereleri kullanıcı gibi Esc ile kapatır; yoksa altındaki düğmeye basılamaz."""
    if sayfa.locator("dialog[open]").count():
        sayfa.keyboard.press("Escape")
        sayfa.wait_for_timeout(300)


def ornegi_ac(sayfa):
    pencere_kapat(sayfa)
    d = sayfa.get_by_role("button", name=re.compile(r"Örne(k|ğ)|Hazır sonu|Demo|Try|sample|finished result", re.I)).first
    if d.count():
        d.click()
        sayfa.wait_for_timeout(1200)


def gez(sayfa):
    """Menüdeki ilk birkaç ekranı açar: genel senaryo da yalnız açılış ekranına bakmasın (Aralık 2026).

    Menü örnek açılmadan kilitliyse önce örnek açılır (22 Aralık 2026: Video İş Etüdü'nün dört sekmesi kilitli
    kaldığı için ajan ölçüm ve analiz ekranlarını hiç görmüyordu)."""
    ana(sayfa)
    pencere_kapat(sayfa)
    menu = sayfa.locator(MENU)
    if any(menu.nth(i).is_disabled() for i in range(min(menu.count(), 5))):
        ornegi_ac(sayfa)
    for i in range(1, min(menu.count(), 5)):
        if menu.count() <= i:   # ekran değişince menü kısalabilir
            break
        menu.nth(i).click()
        sayfa.wait_for_timeout(800)
    acilir_menu(sayfa)


def acilir_menu(sayfa):
    """Telefonda ekranlar bir "Menü" düğmesinin açtığı panelde durabilir (Depo simülasyonu): panelin kendisi nav/aside değil."""
    dugme = sayfa.locator("button[aria-haspopup][aria-controls]:visible").filter(has_text=re.compile(r"men[üu]", re.I)).first
    if not dugme.count():
        return
    panel = sayfa.locator("#" + dugme.get_attribute("aria-controls"))
    for i in range(4):
        dugme.click()
        sayfa.wait_for_timeout(300)
        kalem = panel.locator("button:visible, a:visible")
        if kalem.count() <= i:
            sayfa.keyboard.press("Escape")
            return
        kalem.nth(i).click()
        sayfa.wait_for_timeout(800)


def ornek(sayfa):
    ana(sayfa)
    ornegi_ac(sayfa)


ADIMLAR = {"ziyaretci": [("ana", ana), ("ornek", ornek), ("gez", gez)]}
