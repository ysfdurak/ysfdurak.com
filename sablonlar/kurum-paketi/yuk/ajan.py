"""Kullanıcı gibi deneyen ajan (ortak): projeyi kendi rol senaryosuyla açar, sonra kırmaya çalışır.

Kaynak: ysfdurak.com/sablonlar/kurum-paketi/yuk/ajan.py (sürüm 1). İlk örneği Pusula'da (pusula-is-takip,
tests/ajan/ajan.mjs, docs/AJAN.md); bu sürüm proje bilgisi gerektirmez: projenin tests/yuk/senaryo.py dosyasındaki
basla() ile içeri girer, ADIMLAR'daki ekranları gezer ve her ekranda aynı uç durumları dener.

Neden? Yük testi "ne kadar hızlı" sorusunu cevaplar. Ajan "o anda kullanıcı ne yaşıyor" sorusunu sorar: ham İngilizce
hata, sunucu hatası (5xx), çalışan kod (XSS), telefonda taşan ekran, bağlantı kopunca sessiz kalan ekran.

Personalar:
  gezgin       her rolle her ekran: konsol/sayfa hatası, 5xx, ekranda teknik metin (undefined, NaN, Traceback…)
  form         her ekrandaki metin kutularına uç değerler (HTML/onerror, 5000 karakter, emoji+Türkçe+RTL, yalnız boşluk)
               ve gönder; sonra ekranlar yeniden gezilir: kaydedilen HTML çalışıyor mu (window.__ajan_xss)?
  telefon      360 px ve %125 yazı: yatay taşma, 32 px'ten küçük dokunma alanı (görünmez ::after kenarı sayılır)
  baglanti     ekran adımı sırasında tüm fetch/xhr istekleri düşürülür: ekranda Türkçe bir uyarı var mı, ham metin mi?
  kotu_niyet   gezinti sırasında görülen yazma istekleri bozuk JSON ve 2 MB gövdeyle yeniden gönderilir (5xx olmamalı);
               başka siteden (Origin) gelen yazma isteğinin kabulü bilgi olarak raporlanır
  erisim       her ekranda axe-core (ciddi/kritik ihlaller): etiketsiz düğme, görünen metinle uyuşmayan ad, karşıtlık…
               AXE_JS ortam değişkeni axe.min.js yolunu verir (npm i axe-core); yoksa persona atlanır
  dosya        ekranlardaki dosya seçicilere boş, bozuk, sıkıştırma bombası, Latin-5 kodlu ve 25 MB dosya verilir: sayfa
               donmamalı, hata yakalanmalı, ekranda ham metin değil Türkçe bir ileti olmalı (varsayılan listede değil;
               dosya işleyen projelerde --personalar ile açılır)

Kapsam eşiği (Aralık 2026): bütün personalarda denenen ekran adımlarının %80'inden azına ulaşırsa "orta" bulgu yazılır. Eskiden
tamamlanamayan adımlar yalnız bilgi sayılıyordu; senaryo eskiyince ajan her gece "0 bulgu" diyerek ekranı hiç görmüyordu.

Kullanım:
  python yuk/ajan.py --adres http://127.0.0.1:19001/ --senaryo ../kalkan/tests/yuk/senaryo.py --cikti sonuc/ajan \
      [--anahtar $YUK_TESTI_ANAHTARI] [--etiket "1000 kişi yük altında"] [--sure 600]

İş kuralı reddi (--ret, 24 Aralık 2026): projeler.json'daki ret_alani'nin durum kuralları ('/api/oturum>@503', '/v1/x>=409')
ajana da verilir. Yük katmanı bu yanıtları hata saymaz; ajan da sayamaz. Diyalog'da 1000 sanal kullanıcı açık oturum
sınırını (500) doldurunca ajan "Başla"ya bastığında sunucu doğru olarak 503 ve Türkçe ileti döndü, ajan sohbet kutusunu
30 sn bekleyip adımı "tamamlanamadı" saydı; kapsam %75'e düşüp orta bulgu çıktı (23 Aralık gecesi). Artık adımda böyle
bir yanıt görülürse adım RET_BEKLE sn sonra bir kez yeniden denenir (gerçek kullanıcı "birkaç dakika sonra tekrar dene"
iletisine uyar); yine reddedilirse kapsamdan düşülür ve bilgi yazılır. Ekranda ham teknik metin varsa bu yine bulgudur.
Hiçbir adım tamamlanamadıysa ve hepsi retse "orta" bulgu yazılır: ajan ekranı hiç görmedi.

Senaryoda hazirla(adres) varsa en başta bir kez çağrılır (ör. demo alanını yük gelmeden ayırmak); --bekle sn sonra denemeye geçilir.

Çıktı: <cikti>/rapor.json, <cikti>/kanit/NN.png ve konsolda "BULGU [seviye] (persona) başlık" satırları + "ÖZET: …".
Çıkış kodu: kritik ya da yüksek bulgu varsa 1.

Yanlış alarm kuralları (Pusula'da öğrenildi): sabit süre değil koşul beklenir; ekrandan değil yanıttan sayılır;
her koşu kendi deneme alanını açar (senaryonun basla'sı); bulgu yük altındaysa ve tek geceye özgüyse sabah
kontrolü onu "yük kaynaklı zamanlama olabilir" diye işaretler.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import time
from pathlib import Path

from playwright.sync_api import Error as PwError
from playwright.sync_api import sync_playwright

KAPSAM_ESIGI = 0.8
API_YOLU = re.compile(r"^/(api|v\d+)/")  # okuma isteği denetimi yalnız uygulama uçlarında (statik dosya, favicon değil)
RET_BEKLE = 20  # iş kuralı reddinde yeniden denemeden önce (sn)
HAM = re.compile(
    r"Failed to fetch|NetworkError|Load failed|Unexpected token|is not valid JSON|TypeError|ReferenceError|"
    r"Internal Server Error|Traceback \(most recent|\bundefined\b|\bNaN\b|\[object Object\]"
)
TURKCE_BAGLANTI = re.compile(r"bağlantı|çevrimdışı|internet|ulaşılamı|kaydedilemedi|gönderilemedi|tekrar dene|sunucu", re.I)
YUKLER = {
    "html": '<img src=x onerror="window.__ajan_xss=1"> Palet <b>kalın</b>',
    "uzun": "Uzun" + "x" * 4996,
    "turkce": "İŞÇİ SAĞLIĞI 🦺 kontrolü — מחסן ığüşöç",
    "bosluk": "     ",
}
TASAN_JS = """() => { const W = document.documentElement.clientWidth;
  return [...document.querySelectorAll('body *')].filter((e) => { const r = e.getBoundingClientRect(); return r.width && r.right > W + 4 && !e.children.length; })
    .slice(0, 3).map((e) => e.tagName.toLowerCase() + '.' + String(e.className.baseVal ?? e.className).trim().replace(/\\s+/g, '.') + ' "' + (e.textContent || '').trim().slice(0, 50) + '"').join('; '); }"""

DOKUNMA_JS = """() => [...document.querySelectorAll('button, a[href], select, input:not([type=hidden]), [role=button]')]
  .filter(e => { let r = e.getBoundingClientRect(); const s = getComputedStyle(e);
    // Etiketin içindeki onay kutusu: bütün etiket basılabilir, ölçü etiketin alanıdır
    const l = e.labels && e.labels[0]; if (l) { const lr = l.getBoundingClientRect(); if (lr.width * lr.height > r.width * r.height) r = lr; }
    if (!(r.width > 0 && r.height > 0 && r.top < innerHeight && r.bottom > 0 && s.visibility !== 'hidden')) return false;
    if (e.closest('p, li > span, td') && e.tagName === 'A') return false;   // metin içi bağlantı: kural dışı
    const a = getComputedStyle(e, '::after'); const ek = a.content !== 'none' && a.position === 'absolute' ? -2 * (parseFloat(a.top) || 0) : 0;
    return r.height + ek < 32 || r.width + ek < 32; })
  .map(e => (e.innerText || e.getAttribute('aria-label') || e.getAttribute('title') || e.placeholder || e.tagName).trim().slice(0, 24))
  .filter(Boolean)"""


def dosya_secici(sayfa, eylem, sure=4000):
    """Eylemi yapar, açılan dosya seçiciyi döndürür; `sure` ms içinde açılmazsa None (düğme seçici açmıyor). Yakalama kurulamazsa hata.

    `with sayfa.expect_file_chooser(): tikla()` yarışa açıktır: Playwright yakalama isteğini yanıtını beklemeden yollar, yüklü makinede
    tıklama ondan önce işlenir, düğme tıklanır ama olay gelmez (27 Aralık 2026: 80 denemede 23). Dinleyici önce kurulur, sayfaya
    eklenmeyen bir deneme girdisiyle çalıştığı görülür, sonra eylem yapılır."""
    gelen = []

    def dinle(secici):
        gelen.append(secici)
    sayfa.on("filechooser", dinle)
    try:
        for _ in range(100):
            sayfa.evaluate("() => { const i = document.createElement('input'); i.type = 'file'; i.click() }")
            sayfa.wait_for_timeout(20)
            if gelen:
                break
        else:
            raise PwError("dosya seçici yakalanamıyor (deneme girdisi olay üretmedi)")
        sayfa.wait_for_timeout(50)   # deneme girdisinin geciken olayı eyleminki sanılmasın
        gelen.clear()
        eylem()
        for _ in range(max(1, sure // 20)):
            if gelen:
                return gelen[0]
            sayfa.wait_for_timeout(20)
        return None
    finally:
        sayfa.remove_listener("filechooser", dinle)


class Ajan:
    def __init__(self, a):
        self.a = a
        self.cikti = Path(a.cikti)
        (self.cikti / "kanit").mkdir(parents=True, exist_ok=True)
        self.bulgular: list[dict] = []
        self.gecenler: list[dict] = []
        self.bilgiler: list[str] = []
        self.anahtarlar: set[str] = set()
        self.yazmalar: dict[str, dict] = {}  # "POST /api/x" -> istek örneği
        self.takilan: dict[str, str] = {}  # "rol/adım" -> ağ bozulmadan da tamamlanamayan adımın hatası
        self.planlanan = 0  # bütün personalarda denenen ekran adımı (kapsam eşiği için)
        self.tamamlanan = 0
        self.ret_kurallari = self.ret_coz(getattr(a, "ret", ""))  # [(yol, durum)]: iş kuralı reddi, hata değil
        self.reddedilen: list[str] = []  # iki denemede de iş kuralı reddi alan adımlar (kapsamdan düşülür)
        self.atlanan: list[str] = []  # süre dolduğu için denenmeyen personalar
        self.bitis = time.time() + a.sure
        spec = importlib.util.spec_from_file_location("senaryo", a.senaryo)
        self.sen = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.sen)

    # ---------- kayıt ----------
    def bulgu(self, seviye, persona, baslik, sayfa=None, **ayrinti):
        anahtar = f"{persona}|{baslik}"
        if anahtar in self.anahtarlar:  # aynı bulguyu her ekranda tekrar yazma
            return
        self.anahtarlar.add(anahtar)
        kanit = None
        if sayfa is not None:
            kanit = f"kanit/{len(self.bulgular) + 1:02d}.png"
            try:
                sayfa.screenshot(path=str(self.cikti / kanit))
            except PwError:
                kanit = None
        self.bulgular.append({"seviye": seviye, "persona": persona, "baslik": baslik, "kanit": kanit, **ayrinti})
        print(f"BULGU [{seviye}] ({persona}) {baslik}" + (f" — {ayrinti.get('gercek', '')}" if ayrinti.get("gercek") else ""), flush=True)

    def gecti(self, persona, ne):
        self.gecenler.append({"persona": persona, "ne": ne})
        print(f"geçti   ({persona}) {ne}", flush=True)

    def bilgi(self, ne):
        self.bilgiler.append(ne)
        print(f"bilgi   {ne}", flush=True)

    # ---------- oturum ----------
    def oturum(self, tarayici, rol, genislik=None, yazi=None):
        baslik = {"X-Yuk-Testi": self.a.anahtar} if self.a.anahtar else {}
        g = genislik or getattr(self.sen, "ROL_EKRAN", {}).get(rol, 1280)
        # Yazı büyütme (%125) satır içi stil ister; projelerin CSP'si (style-src 'self') bunu doğru olarak engeller.
        # CSP yalnız telefon personasında atlanır; form personasında açık kalır ki XSS gerçek kullanıcı gibi ölçülsün.
        bag = tarayici.new_context(ignore_https_errors=self.a.adres.startswith("https://localhost"), viewport={"width": g, "height": 800}, locale="tr-TR", timezone_id="Europe/Istanbul",
                                   extra_http_headers=baslik, bypass_csp=bool(yazi))
        bag.set_default_timeout(30000)  # yük altında ekran geç gelebilir: koşul beklenir, süre değil
        sayfa = bag.new_page()
        sayfa._ajan = {"konsol": [], "hata": [], "5xx": [], "ret": [], "4xx": []}
        sayfa.on("console", lambda m: m.type == "error" and "Failed to load resource" not in m.text and sayfa._ajan["konsol"].append(m.text[:200]))
        sayfa.on("pageerror", lambda e: sayfa._ajan["hata"].append(str(e)[:200]))
        sayfa.on("response", lambda r: self.yanit_kaydet(sayfa, r))
        sayfa.on("request", lambda r: self.yazma_kaydet(r))
        self.sen.basla(sayfa, self.a.adres, rol)
        if yazi:
            sayfa.add_style_tag(content=f"html{{font-size:{yazi}!important}}")
        return bag, sayfa

    def yol(self, url):
        return re.sub(r"^https?://[^/]+", "", url).split("?")[0][:80]

    def yazma_kaydet(self, r):
        if r.method in ("POST", "PUT", "PATCH", "DELETE") and r.url.startswith(self.a.adres.rstrip("/")) and r.resource_type in ("fetch", "xhr"):
            yol = re.sub(r"/[0-9a-fA-F-]{6,}|/[A-Z]{1,4}-\d+", "/:id", self.yol(r.url))  # kimlikleri birleştir
            k = f"{r.method} {yol}"
            if k not in self.yazmalar and len(self.yazmalar) < 8:
                self.yazmalar[k] = {"method": r.method, "url": r.url, "headers": {h: v for h, v in r.headers.items() if h in ("content-type", "x-csrf", "x-csrf-token")}}

    def adimlar(self, rol):
        tekil, gorulen = [], set()
        for ad, fn in self.sen.ADIMLAR[rol]:
            if ad not in gorulen:
                gorulen.add(ad)
                tekil.append((ad, fn))
        return tekil

    @staticmethod
    def hata_ozeti(e, sinir=260):
        """Playwright hatasının ilk satırı + beklenen öğe ("waiting for …"): sabah kontrolü günlükten hangi düğmede
        takıldığını görebilsin (eskiden 90 harfte kesiliyordu: 'waiting for get_by_role("button", n')."""
        satirlar = [x.strip() for x in str(e).splitlines() if x.strip()]
        bas = satirlar[0] if satirlar else ""
        bekle = next((x.lstrip("- ") for x in satirlar[1:] if "waiting for" in x or "intercepts pointer events" in x), "")
        return (f"{type(e).__name__}: {bas}" + (f" · {bekle}" if bekle else ""))[:sinir]

    @staticmethod
    def ret_coz(ret: str) -> list[tuple[str, int]]:
        """projeler.json ret_alani'nden durum kuralları: '/api/oturum>@503' ya da '/v1/x>=409' (virgülle birden çok).
        Alan kuralları ('/api/uc>alan') yanıt gövdesine bakar; ajan ekrandan değil yanıttan saydığı için yok sayılır."""
        kurallar = []
        for parca in (ret or "").split(","):
            yol, _, kosul = parca.strip().partition(">")
            if yol and kosul[:1] in "@=" and kosul[1:].isdigit():
                kurallar.append((yol, int(kosul[1:])))
        return kurallar

    def ret_mi(self, yol: str, durum: int) -> bool:
        return any(yol == y and durum == d for y, d in self.ret_kurallari)

    def yanit_kaydet(self, sayfa, r):
        yol = self.yol(r.url)
        if self.ret_mi(yol, r.status):
            sayfa._ajan["ret"].append(f"{r.status} {r.request.method} {yol}")
        elif r.status >= 500:
            sayfa._ajan["5xx"].append(f"{r.status} {r.request.method} {yol}")
        elif 400 <= r.status < 500 and r.request.method == "GET" and API_YOLU.search(yol) and r.url.startswith(self.a.adres.rstrip("/")):
            # Ekranın kendi okuma isteği 4xx aldı: ekran göremeyeceği (403), olmayan (404) ya da oturum gerektiren (401) veriyi
            # istiyor. Oturumsuz açılışın 401'i de buradan görünür (24 Aralık 2026: Nabız kurum açılışı her gece 1000 kez 401
            # aldı; ajan yalnız 5xx'e bakıyor, "Failed to load resource" konsol iletilerini de elediği için görmedi).
            sayfa._ajan["4xx"].append(f"{r.status} GET {yol}")

    def adim(self, sayfa, ad, fn, rol=None):
        self.planlanan += 1
        k = getattr(sayfa, "_ajan", None)
        for deneme in (1, 2):
            if k is not None:
                k["ret"].clear()
            try:
                fn(sayfa)
                self.tamamlanan += 1
                return True
            except Exception as e:  # adım tamamlanamadı: yük altında zaman aşımı olabilir, bulgu değil bilgi
                ozet = self.hata_ozeti(e)
                ret = list(k["ret"]) if k is not None else []
                if ret:   # reddi gören kullanıcı ham teknik metin değil ne yapacağını söyleyen ileti görmeli
                    try:
                        metin = sayfa.locator("body").inner_text(timeout=5000)
                    except PwError:
                        metin = ""
                    m = HAM.search(metin)
                    if m:
                        self.bulgu("orta", "gezgin", f"İş kuralı reddinde ekranda ham teknik metin: \"{m.group(0)}\"", sayfa,
                                   ekran=ad, beklenen="Kullanıcıya Türkçe ve ne yapacağını söyleyen ileti",
                                   gercek=metin[max(0, m.start() - 60): m.end() + 60].replace("\n", " "))
                try:
                    sayfa.reload()
                except PwError:
                    pass
                if ret and deneme == 1:
                    self.bilgi(f"iş kuralı reddi: {rol + '/' if rol else ''}{ad} ({ret[0]}); {RET_BEKLE} sn sonra yeniden deneniyor")
                    time.sleep(RET_BEKLE)
                    continue
                if ret:
                    # Gerçek kullanıcı da burada bekler: kapsamdan düşülür ama ekranın ne dediği yine denetlenir
                    self.planlanan -= 1
                    self.reddedilen.append(f"{rol + '/' if rol else ''}{ad}")
                    self.bilgi(f"iş kuralı reddi iki denemede de: {rol + '/' if rol else ''}{ad} ({ret[0]}); kapsamdan düşüldü")
                    return False
                if rol:
                    self.takilan[f"{rol}/{ad}"] = ozet
                self.bilgi(f"adım tamamlanamadı: {rol + '/' if rol else ''}{ad} ({ozet})")
                return False
        return False

    def ekran_denetle(self, persona, sayfa, ekran, dort_yuz=False):
        """dort_yuz: ekranın okuma isteklerindeki 4xx de denetlenir (yalnız gezgin: öteki personalar 4xx'i bilerek üretir)."""
        k = sayfa._ajan
        if dort_yuz and k["4xx"]:
            self.bulgu("orta", persona, f"Ekranın okuma isteği reddedildi: {k['4xx'][0]}", sayfa, ekran=ekran,
                       beklenen="Ekran yalnız rolünün görebildiği veriyi ister; oturumsuz durum 2xx ve durum bilgisiyle söylenir (hata defteri, 14 Aralık 2026)",
                       gercek="; ".join(sorted(set(k["4xx"]))[:3]))
        if k["hata"]:
            self.bulgu("yüksek", persona, "Sayfada yakalanmamış JavaScript hatası", sayfa, ekran=ekran, gercek=k["hata"][0])
        if k["5xx"]:
            self.bulgu("yüksek", persona, f"Sunucu hatası: {k['5xx'][0]}", sayfa, ekran=ekran, gercek="; ".join(sorted(set(k["5xx"]))[:3]))
        if k["konsol"]:
            self.bulgu("orta", persona, "Konsolda hata", sayfa, ekran=ekran, gercek=k["konsol"][0])
        try:
            metin = sayfa.locator("body").inner_text(timeout=5000)
        except PwError:
            metin = ""
        m = HAM.search(metin)
        if m:
            self.bulgu("orta", persona, f"Ekranda ham teknik metin: \"{m.group(0)}\"", sayfa, ekran=ekran,
                       beklenen="Kullanıcıya Türkçe ve ne yapacağını söyleyen ileti", gercek=metin[max(0, m.start() - 60): m.end() + 60].replace("\n", " "))
        for anahtar in k:
            k[anahtar].clear()

    # ---------- personalar ----------
    def gezgin(self, tarayici):
        for rol in self.sen.ROLLER:
            if time.time() > self.bitis:
                return
            bag, sayfa = self.oturum(tarayici, rol)
            # Girişin (basla: kişi seçimi, PIN) istekleri kendi adıyla denetlenir; yoksa ilk ekranın üstüne yazılıyordu
            # (24 Aralık 2026: Nabız şefinin girişte açtığı Özet'in 403'ü "sef/kayip" diye raporlandı)
            self.ekran_denetle("gezgin", sayfa, f"{rol}/basla", dort_yuz=True)
            tamam = 0
            for ad, fn in self.adimlar(rol):
                if self.adim(sayfa, ad, fn, rol):
                    tamam += 1
                self.ekran_denetle("gezgin", sayfa, f"{rol}/{ad}", dort_yuz=True)
            self.gecti("gezgin", f"{rol}: {tamam}/{len(self.adimlar(rol))} ekran gezildi")
            bag.close()

    def form(self, tarayici):
        for rol in self.sen.ROLLER:
            if time.time() > self.bitis:
                return
            bag, sayfa = self.oturum(tarayici, rol)
            denenen = 0
            for ad, fn in self.adimlar(rol):
                if not self.adim(sayfa, ad, fn):
                    continue
                kutular = sayfa.locator("main input[type=text]:visible, main input:not([type]):visible, main input[type=search]:visible, main textarea:visible")
                if not kutular.count():
                    continue
                for ad_yuk, deger in YUKLER.items():
                    try:
                        if not self.adim(sayfa, ad, fn):  # her yük için ekranı temiz aç
                            break
                        kutu = sayfa.locator("main textarea:visible, main input[type=text]:visible, main input:not([type]):visible").first
                        kutu.fill(deger, timeout=5000)
                        gonder = sayfa.locator("main button[type=submit]:visible, main form button:visible").first
                        if gonder.count():
                            gonder.click(timeout=5000)
                        else:
                            kutu.press("Enter")
                        sayfa.wait_for_load_state("networkidle", timeout=15000)
                        denenen += 1
                    except PwError:
                        pass  # zorunlu alan ya da kapalı düğme: uç değer reddedilmiş olabilir, sorun değil
                    self.ekran_denetle("form", sayfa, f"{rol}/{ad}/{ad_yuk}")
            # Kaydedilen değerler başka ekranlarda gösterilirken HTML çalışıyor mu? Ekranları yeniden gez.
            xss = False
            for ad, fn in self.adimlar(rol):
                self.adim(sayfa, ad, fn)
                try:
                    xss = xss or bool(sayfa.evaluate("() => window.__ajan_xss === 1"))
                except PwError:
                    pass
                if xss:
                    self.bulgu("kritik", "form", "Kaydedilen HTML ekranda çalışıyor (XSS)", sayfa, ekran=f"{rol}/{ad}",
                               beklenen="Metin olarak gösterilmeli", gercek="<img onerror> çalıştı")
                    break
            if not xss:
                self.gecti("form", f"{rol}: {denenen} uç değer gönderildi; HTML hiçbir ekranda çalışmadı")
            bag.close()

    def telefon(self, tarayici):
        for rol in self.sen.ROLLER:
            if time.time() > self.bitis:
                return
            bag, sayfa = self.oturum(tarayici, rol, genislik=360, yazi="125%")
            for ad, fn in self.adimlar(rol):
                if not self.adim(sayfa, ad, fn):
                    continue
                sayfa.add_style_tag(content="html{font-size:125%!important}")
                tasma = sayfa.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
                if tasma > 4:
                    # Orta: sabah kontrolü yalnız orta ve üstünü bildirir; Kalkan'daki 35 px'lik taşma "düşük" kaldığı için
                    # her gece yazılıp hiç bildirilmedi (30 Aralık 2026). Taşan öğe de yazılır: yalnız geniş yedek yazı tipinde
                    # (GitHub makinesi, bazı telefonlar) çıkan taşma yerelde kolay üretilmiyor.
                    self.bulgu("orta", "telefon", f"360 px + %125 yazıda yatay taşma ({rol}/{ad})", sayfa,
                               beklenen="Yatay kaydırma olmamalı", gercek=f"{tasma} px; taşan: {sayfa.evaluate(TASAN_JS) or '?'}")
                kucuk = sayfa.evaluate(DOKUNMA_JS)
                if len(kucuk) > 3:
                    self.bulgu("düşük", "telefon", f"Dokunma alanı 32 px'ten küçük öğeler ({rol}/{ad})", sayfa,
                               beklenen="≥ 44 px (en az 32 px)", gercek=", ".join(kucuk[:8]))
            self.gecti("telefon", f"{rol}: telefon görünümünde ekranlar denetlendi")
            bag.close()

    def baglanti(self, tarayici):
        rol = max(self.sen.ROLLER, key=self.sen.ROLLER.get)  # en kalabalık rol (çoğunlukla sahadaki çalışan)
        bag, sayfa = self.oturum(tarayici, rol)
        sayfa.set_default_timeout(8000)
        for ad, fn in self.adimlar(rol):
            if time.time() > self.bitis:
                break
            dusen = []

            def dusur(route):
                if route.request.resource_type in ("fetch", "xhr"):
                    dusen.append(route.request.url)
                    return route.abort("internetdisconnected")
                return route.continue_()

            sayfa.route("**/*", dusur)
            hata = ""
            try:
                fn(sayfa)
                basarili = True
            except Exception as e:
                basarili = False
                hata = self.hata_ozeti(e)
            sayfa.unroute("**/*")
            if not dusen:
                continue  # bu ekran sunucuya gitmedi
            metin = sayfa.locator("body").inner_text(timeout=5000) if sayfa.url.startswith("http") else ""
            ham = HAM.search(metin)
            if ham:  # aynı ham metin tek bulgu (kök neden çoğunlukla tek bir catch); ilk görüldüğü ekran yazılır
                self.bulgu("orta", "baglanti", f"Bağlantı kopunca ham metin: \"{ham.group(0)}\"", sayfa, ekran=f"{rol}/{ad}",
                           beklenen="Türkçe: bağlantı yok, kaydedilmedi, tekrar dene", gercek=metin[max(0, ham.start() - 60): ham.end() + 60].replace("\n", " "))
            elif basarili:
                self.bilgi(f"baglanti: {rol}/{ad} istekler düşerken de tamamlandı (çevrimdışı kuyruk ya da önbellek olabilir)")
            elif TURKCE_BAGLANTI.search(metin):
                self.gecti("baglanti", f"{rol}/{ad}: bağlantı kopunca Türkçe uyarı var")
            elif f"{rol}/{ad}" in self.takilan:
                # Adım ağ bozulmadan da (gezgin) tamamlanamadı: bağlantı denemesi ölçülemedi, uygulamanın bağlantı iletisi
                # hakkında bir şey söylemez. Yük altında 4–5 Aralık 2026'da Nabız'da böyle yanlış "uyarı yok" bulgusu çıktı.
                self.bilgi(f"baglanti: {rol}/{ad} ölçülemedi; adım bağlantı kopmadan da takılıyor ({self.takilan[f'{rol}/{ad}']})")
            else:
                yollar = ", ".join(sorted({u.split("://", 1)[-1].split("/", 1)[-1].split("?")[0] for u in dusen}))[:200]
                ekranda = " ".join(metin.split())[-160:]
                self.bulgu("düşük", "baglanti", f"Bağlantı kopunca ekranda uyarı yok ({rol}/{ad})", sayfa,
                           beklenen="Kullanıcıya işlemin olmadığı söylenmeli",
                           gercek=f"{len(dusen)} istek düştü (/{yollar}), ekranda bağlantı iletisi yok; adım: {hata or 'tamamlandı'}; ekranın sonu: \"{ekranda}\"")
            sayfa._ajan["konsol"].clear()
            try:
                sayfa.reload()
            except PwError:
                pass
        bag.close()

    def dosya_ornekleri(self):
        """Dosya işleyen ekranlar için uç örnekler (geçici klasörde üretilir)."""
        import tempfile
        import zipfile
        k = Path(tempfile.mkdtemp(prefix="ajan-dosya-"))
        (k / "bos.xlsx").write_bytes(b"")
        (k / "bozuk.xlsx").write_bytes(b"PK\x03\x04" + os.urandom(4000))
        with zipfile.ZipFile(k / "bomba.xlsx", "w", zipfile.ZIP_DEFLATED) as z:  # ~300 KB, açılınca ~300 MB
            z.writestr("[Content_Types].xml", "<Types/>")
            z.writestr("xl/worksheets/sheet1.xml", b"0" * 300_000_000)
        (k / "latin5.csv").write_bytes("Ürün;Şube;Tutar\nİŞÇİ GÜVENLİĞİ;Çorlu;1.250,50\n".encode("iso-8859-9"))
        with open(k / "buyuk.csv", "w", encoding="utf-8") as f:
            f.write("tarih;bolum;tutar\n")
            satir = "2026-12-01;Depo;123,45\n"
            f.write(satir * (25_000_000 // len(satir)))
        return k

    TETIK = re.compile(r"dosya|[iİ]çe a(ktar|l)|yükle|seç|\baç\b|import|open|upload|browse", re.I)

    def dosya_tetikleri(self, sayfa):
        """Dosya seçiciyi açan öğeler. Gizli <input type=file> çoğunlukla bir düğmenin tıklamasıyla, o anda eklenen
        dinleyiciyle okunur; gizli girdiye doğrudan dosya vermek hiçbir şeyi tetiklemez (Aralık 2026: Zaman Etüdü'nde
        yanlış "ekranda değişiklik yok" bulgusu). Bu yüzden kullanıcı gibi düğmeye basılır ve açılan seçiciye dosya verilir."""
        adaylar = sayfa.locator("button:visible, label:visible, [role=button]:visible, input[type=file]:visible").filter(has_text=self.TETIK)
        gorunur = sayfa.locator("input[type=file]:visible")
        return [("girdi", i) for i in range(min(gorunur.count(), 3))] + [("dugme", i) for i in range(min(adaylar.count(), 6))]

    def dosya_ver(self, sayfa, tur, i, yol):
        if tur == "girdi":
            sayfa.locator("input[type=file]:visible").nth(i).set_input_files(str(yol), timeout=5000)
            return "dosya girdisi"
        el = sayfa.locator("button:visible, label:visible, [role=button]:visible, input[type=file]:visible").filter(has_text=self.TETIK).nth(i)
        ad = (el.inner_text(timeout=2000) or "").strip().split("\n")[0][:30]
        secici = dosya_secici(sayfa, lambda: el.click(timeout=3000), 2000)
        if secici is None:
            return None
        secici.set_files(str(yol))
        return ad

    def dosya(self, tarayici):
        ornekler = self.dosya_ornekleri()
        ileti = re.compile(r"dosya|okunamad|desteklenm|bozuk|boş|büyük|geçersiz|açılamad|hata|sınır|tanınmad|bulunamad|görünmüyor", re.I)
        for rol in self.sen.ROLLER:
            if time.time() > self.bitis:
                return
            bag, sayfa = self.oturum(tarayici, rol)
            denenen = 0
            for ad, fn in self.adimlar(rol):
                if not self.adim(sayfa, ad, fn):
                    continue
                for tur, i in self.dosya_tetikleri(sayfa):
                    for yol in sorted(ornekler.iterdir()):
                        if not self.adim(sayfa, ad, fn):
                            break
                        once = sayfa.locator("body").inner_text(timeout=5000)
                        try:
                            tetik = self.dosya_ver(sayfa, tur, i, yol)
                        except PwError as e:   # sessiz kalırsa denenmemiş düğme denenmiş görünür
                            self.bilgi(f"dosya: öğe denenemedi ({rol}/{ad}, {tur} {i + 1}): {str(e).splitlines()[0][:100]}")
                            break
                        if tetik is None:
                            break  # bu öğe dosya seçici açmıyor
                        t0 = time.time()
                        try:  # sayfa donduysa (sıkıştırma bombası, ana iş parçacığında dev dosya) bu çağrı yanıt vermez
                            sayfa.wait_for_function("() => true", timeout=20000)
                        except PwError:
                            self.bulgu("yüksek", "dosya", f"{yol.name} seçilince sayfa 20 sn yanıt vermedi ({rol}/{ad} · {tetik})", sayfa,
                                       beklenen="Boyut/oran sınırı ile reddedilmeli ya da işçide (worker) işlenmeli")
                            break
                        sayfa.wait_for_timeout(1500)
                        t1 = time.time()  # donma geç de başlayabilir (dosya önce okunur, sonra çözümlenir): 5 sn'de kesmek personayı yarıda bırakıyordu
                        try:
                            sonra = sayfa.locator("body").inner_text(timeout=45000)
                        except PwError:
                            self.bulgu("yüksek", "dosya", f"{yol.name} seçilince sayfa 45 sn yanıt vermedi ({rol}/{ad} · {tetik})", sayfa,
                                       beklenen="Boyut/oran sınırı ile reddedilmeli ya da işçide (worker) işlenmeli")
                            break
                        if time.time() - t1 > 5:
                            self.bulgu("orta", "dosya", f"{yol.name} seçilince sayfa {time.time() - t1:.0f} sn dondu ({rol}/{ad} · {tetik})", sayfa,
                                       beklenen="Sınır dosya çözümlenmeden önce denetlenmeli ya da iş işçide (worker) yapılmalı")
                        self.ekran_denetle("dosya", sayfa, f"{rol}/{ad}/{tetik}/{yol.name}")
                        denenen += 1
                        if yol.name not in ("bos.xlsx", "bozuk.xlsx", "bomba.xlsx"):
                            continue
                        yeni = "\n".join(s for s in sonra.splitlines() if s.strip() and s not in once.splitlines())
                        if not yeni:
                            self.bulgu("düşük", "dosya", f"{yol.name} seçildi, ekranda hiçbir şey değişmedi ({rol}/{ad} · {tetik})", sayfa,
                                       beklenen="Dosyanın okunamadığını söyleyen Türkçe ileti", gercek=f"{time.time() - t0:.1f} sn sonra değişiklik yok")
                        elif not ileti.search(yeni):
                            self.bilgi(f"dosya: {yol.name} sonrası yeni metin dosya iletisine benzemiyor ({rol}/{ad} · {tetik}): {yeni[:80]}")
            if denenen:
                self.gecti("dosya", f"{rol}: {denenen} uç dosya denendi")
            else:
                self.bilgi(f"dosya: {rol} rolünde dosya seçici açan öğe bulunamadı")
            bag.close()

    def erisim(self, tarayici):
        yol = os.environ.get("AXE_JS", "")
        if not yol or not os.path.isfile(yol):
            # İstenen persona koşmadıysa temiz rapor yanıltır (hata defteri: "Ajan bir personası çökünce kapsam sessizce düştü")
            self.bulgu("orta", "kapsam", "erisim personası denenmedi: AXE_JS (axe.min.js yolu) yok",
                       beklenen="npm i axe-core; AXE_JS=<yol>/node_modules/axe-core/axe.min.js", gercek=yol or "boş")
            return
        axe = Path(yol).read_text(encoding="utf-8")
        gorulen = set()
        for rol in self.sen.ROLLER:
            if time.time() > self.bitis:
                return
            for genislik in (1280, 390):
                bag, sayfa = self.oturum(tarayici, rol, genislik=genislik, yazi="100%")  # yazi: CSP atlanır (axe satır içi eklenir)
                for ad, fn in self.adimlar(rol):
                    if not self.adim(sayfa, ad, fn):
                        continue
                    try:
                        sayfa.add_script_tag(content=axe)
                        ihlal = sayfa.evaluate("""async () => (await axe.run(document, {resultTypes: ['violations']})).violations
                            .filter(v => ['serious', 'critical'].includes(v.impact))
                            .map(v => [v.id, v.help, v.nodes.length, v.nodes[0].html.slice(0, 120)])""")
                    except PwError as e:
                        self.bilgi(f"erisim: {rol}/{ad} denetlenemedi ({str(e)[:80]})")
                        continue
                    for kural, yardim, n, ornek in ihlal:
                        if kural in gorulen:
                            continue
                        gorulen.add(kural)
                        self.bulgu("orta", "erisim", f"Erişilebilirlik: {kural} ({rol}/{ad}, {genislik} px)", sayfa,
                                   beklenen=yardim, gercek=f"{n} öğe; ilki: {ornek}")
                bag.close()
        if not gorulen:
            self.gecti("erisim", "ciddi/kritik axe ihlali yok (1280 ve 390 px)")

    def kotu_niyet(self, tarayici):
        if not self.yazmalar:
            self.bilgi("kotu_niyet: gezintide yazma isteği görülmedi, denenmedi")
            return
        rol = next(iter(self.sen.ROLLER))
        bag, sayfa = self.oturum(tarayici, rol)
        istek = bag.request
        for k, r in list(self.yazmalar.items())[:6]:
            tur = {"content-type": "application/json", **({"X-Yuk-Testi": self.a.anahtar} if self.a.anahtar else {}), "origin": self.a.adres.rstrip("/")}
            for ad, govde in (("bozuk JSON", "{bozuk"), ("2 MB gövde", json.dumps({"x": "a" * 2_000_000}))):
                try:
                    y = istek.fetch(r["url"], method=r["method"], headers=tur, data=govde, timeout=30000)
                    if y.status >= 500:
                        self.bulgu("yüksek", "kotu_niyet", f"{ad} → sunucu hatası {y.status}: {k}", None, beklenen="4xx ile reddedilmeli", gercek=str(y.status))
                    elif y.status == 421:
                        # 421: istek uygulamaya hiç ulaşmadı (ters vekil kipinde Host denetimi). Geçti saymak sahte temiz rapor olur.
                        self.bilgi(f"kotu_niyet: {k} {ad} → 421, uygulamaya ulaşmadı (Host denetimi); ölçülemedi")
                    else:
                        self.gecti("kotu_niyet", f"{k} {ad} → {y.status}")
                except PwError as e:
                    self.bulgu("orta", "kotu_niyet", f"{ad} isteği yanıtsız kaldı: {k}", None, gercek=str(e)[:120])
            try:
                y = istek.fetch(r["url"], method=r["method"], headers={**tur, "origin": "https://kotu.site"}, data="{}", timeout=30000)
                if y.status < 400:
                    self.bilgi(f"kotu_niyet: başka siteden (Origin) {k} → {y.status}; çerezler SameSite değilse sunucu tarafı Origin denetimi önerilir")
                else:
                    self.gecti("kotu_niyet", f"{k} başka siteden → {y.status}")
            except PwError:
                pass
        bag.close()

    def hazirla(self):
        """Senaryonun isteğe bağlı hazirla(adres) işlevi yük başlamadan çalışır, sonra --bekle kadar beklenir. Demo alanı
        sayısı sınırlı projede (Destek: 200) yük alanların hepsini doldurduğu için ajan içeri giremiyordu (15 Aralık 2026)."""
        if hasattr(self.sen, "hazirla"):
            try:
                self.sen.hazirla(self.a.adres)
                self.bilgi("hazırlık yapıldı (senaryo hazirla)")
            except Exception as e:  # hazırlık olmadan da denenir; içeri giremezse persona bulgusu yazılır
                self.bilgi(f"hazırlık yapılamadı: {self.hata_ozeti(e)}")
        if self.a.bekle:
            time.sleep(self.a.bekle)
        self.bitis = time.time() + self.a.sure  # bekleme, deneme süresinden yemez

    def calistir(self):
        self.hazirla()
        with sync_playwright() as p:
            tarayici = p.chromium.launch(**({"executable_path": os.environ["CHROME_PATH"]} if os.environ.get("CHROME_PATH") else {}))
            for ad in self.a.personalar.split(","):
                if time.time() > self.bitis:
                    self.bilgi(f"süre doldu ({self.a.sure} sn): {ad} ve sonrası denenmedi")
                    self.atlanan = self.a.personalar.split(",")[self.a.personalar.split(",").index(ad):]
                    break
                try:
                    getattr(self, ad)(tarayici)
                except Exception as e:  # bir persona çökse de diğerleri koşsun; ama sessiz kalmaz (kapsam kaybı)
                    self.bilgi(f"{ad} personası yarıda kaldı: {type(e).__name__}: {str(e)[:150]}")
                    self.bulgu("orta", "kapsam", f"{ad} personası yarıda kaldı", beklenen="Persona sonuna kadar koşmalı",
                               gercek=f"{type(e).__name__}: {str(e)[:150]}")
            tarayici.close()
        oran = self.tamamlanan / self.planlanan if self.planlanan else None
        if oran is not None and oran < KAPSAM_ESIGI:
            self.bulgu("orta", "kapsam", f"Ajan denenen ekran adımlarının yalnız %{oran * 100:.0f}'ine ulaşabildi ({self.tamamlanan}/{self.planlanan})",
                       beklenen=f"En az %{KAPSAM_ESIGI * 100:.0f}: senaryo seçicileri güncel mi, deneme alanı sınırı mı, anahtar verildi mi?",
                       gercek="; ".join(f"{k}: {v[:90]}" for k, v in list(self.takilan.items())[:3]))
        if self.reddedilen and not self.tamamlanan:
            self.bulgu("orta", "kapsam", f"Ajan hiçbir ekrana ulaşamadı: {len(self.reddedilen)} adımın hepsi iş kuralı reddi aldı",
                       beklenen="Yük altında da en az bir adım geçmeli (sınır mı çok düşük, ajan mı geç kaldı?)",
                       gercek=", ".join(self.reddedilen[:5]))
        if self.atlanan:
            self.bulgu("düşük", "kapsam", f"Süre doldu, denenmeyen persona: {', '.join(self.atlanan)}",
                       beklenen="--sure artırılmalı ya da persona listesi daraltılmalı")
        agir = sum(1 for b in self.bulgular if b["seviye"] in ("kritik", "yüksek"))
        rapor = {"kapsam": {"planlanan": self.planlanan, "tamamlanan": self.tamamlanan, "atlanan": self.atlanan, "reddedilen": self.reddedilen},"tarih": time.strftime("%Y-%m-%dT%H:%M:%S"), "adres": self.a.adres, "etiket": self.a.etiket, "senaryo": self.a.senaryo,
                 "bulgu": len(self.bulgular), "agir": agir, "gecen": len(self.gecenler),
                 "bulgular": self.bulgular, "gecenler": self.gecenler, "bilgiler": self.bilgiler}
        (self.cikti / "rapor.json").write_text(json.dumps(rapor, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\nÖZET: {len(self.bulgular)} bulgu ({agir} kritik/yüksek), {len(self.gecenler)} geçen deneme, {len(self.bilgiler)} bilgi → {self.cikti / 'rapor.json'}")
        return 1 if agir else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--adres", required=True, help="projenin adresi, sonda / ile")
    ap.add_argument("--senaryo", required=True, help="projenin tests/yuk/senaryo.py dosyası")
    ap.add_argument("--cikti", default="sonuc/ajan")
    ap.add_argument("--anahtar", default="", help="YUK_TESTI_ANAHTARI (deneme alanı sınırlarına takılmamak için)")
    ap.add_argument("--etiket", default="")
    ap.add_argument("--sure", type=int, default=600, help="en çok süre (sn)")
    ap.add_argument("--bekle", type=int, default=0, help="hazırlıktan sonra denemeye başlamadan beklenecek süre (sn); yük tepeye çıksın diye")
    ap.add_argument("--personalar", default="gezgin,form,telefon,baglanti,kotu_niyet")
    ap.add_argument("--ret", default="", help="iş kuralı reddi (projeler.json ret_alani): '/api/oturum>@503'; hata sayılmaz")
    a = ap.parse_args()
    if not a.adres.endswith("/"):
        a.adres += "/"
    raise SystemExit(Ajan(a).calistir())


if __name__ == "__main__":
    main()
