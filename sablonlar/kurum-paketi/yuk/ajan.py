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

Kullanım:
  python yuk/ajan.py --adres http://127.0.0.1:19001/ --senaryo ../kalkan/tests/yuk/senaryo.py --cikti sonuc/ajan \
      [--anahtar $YUK_TESTI_ANAHTARI] [--etiket "1000 kişi yük altında"] [--sure 600]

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
        bag = tarayici.new_context(viewport={"width": g, "height": 800}, locale="tr-TR", timezone_id="Europe/Istanbul",
                                   extra_http_headers=baslik, bypass_csp=bool(yazi))
        bag.set_default_timeout(30000)  # yük altında ekran geç gelebilir: koşul beklenir, süre değil
        sayfa = bag.new_page()
        sayfa._ajan = {"konsol": [], "hata": [], "5xx": []}
        sayfa.on("console", lambda m: m.type == "error" and "Failed to load resource" not in m.text and sayfa._ajan["konsol"].append(m.text[:200]))
        sayfa.on("pageerror", lambda e: sayfa._ajan["hata"].append(str(e)[:200]))
        sayfa.on("response", lambda r: r.status >= 500 and sayfa._ajan["5xx"].append(f"{r.status} {r.request.method} {self.yol(r.url)}"))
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

    def adim(self, sayfa, ad, fn, rol=None):
        try:
            fn(sayfa)
            return True
        except Exception as e:  # adım tamamlanamadı: yük altında zaman aşımı olabilir, bulgu değil bilgi
            ozet = self.hata_ozeti(e)
            if rol:
                self.takilan[f"{rol}/{ad}"] = ozet
            self.bilgi(f"adım tamamlanamadı: {rol + '/' if rol else ''}{ad} ({ozet})")
            try:
                sayfa.reload()
            except PwError:
                pass
            return False

    def ekran_denetle(self, persona, sayfa, ekran):
        k = sayfa._ajan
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
            tamam = 0
            for ad, fn in self.adimlar(rol):
                if self.adim(sayfa, ad, fn, rol):
                    tamam += 1
                self.ekran_denetle("gezgin", sayfa, f"{rol}/{ad}")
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
                    self.bulgu("düşük", "telefon", f"360 px + %125 yazıda yatay taşma ({rol}/{ad})", sayfa,
                               beklenen="Yatay kaydırma olmamalı", gercek=f"{tasma} px")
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

    def calistir(self):
        with sync_playwright() as p:
            tarayici = p.chromium.launch(**({"executable_path": os.environ["CHROME_PATH"]} if os.environ.get("CHROME_PATH") else {}))
            for ad in self.a.personalar.split(","):
                if time.time() > self.bitis:
                    self.bilgi(f"süre doldu ({self.a.sure} sn): {ad} ve sonrası denenmedi")
                    break
                try:
                    getattr(self, ad)(tarayici)
                except Exception as e:  # bir persona çökse de diğerleri koşsun
                    self.bilgi(f"{ad} personası yarıda kaldı: {type(e).__name__}: {str(e)[:150]}")
            tarayici.close()
        agir = sum(1 for b in self.bulgular if b["seviye"] in ("kritik", "yüksek"))
        rapor = {"tarih": time.strftime("%Y-%m-%dT%H:%M:%S"), "adres": self.a.adres, "etiket": self.a.etiket, "senaryo": self.a.senaryo,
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
    ap.add_argument("--personalar", default="gezgin,form,telefon,baglanti,kotu_niyet")
    a = ap.parse_args()
    if not a.adres.endswith("/"):
        a.adres += "/"
    raise SystemExit(Ajan(a).calistir())


if __name__ == "__main__":
    main()
