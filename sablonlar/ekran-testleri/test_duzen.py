"""duzen ve bos bölümleri: bozuk sayfadaki her sorun bulunmalı, düzgün sayfada hiçbiri çıkmamalı (Playwright Chromium ister).

Çalıştırma: python3 -m unittest sablonlar/ekran-testleri/test_duzen.py
"""
import functools
import http.server
import os
import sys
import tempfile
import threading
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ekran_testleri import Kosu, sync_playwright  # noqa: E402

BAS = "<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width'><style>body{margin:0}</style><main>"
BOZUK = BAS + """
<p>null</p><p>Süre 1 yıldır [doğrulanacak: uzmanla]</p><p style="width:500px">Telefona sığmayan uzun bir açıklama yazısı</p>
<div id=dar style="width:80px;white-space:nowrap;overflow:hidden">Kutusunda kesilen uzun yazı</div>
<input type=number id=kg value=12 onwheel="this.value--">
<select id=borg><option value="">Seç<option>1 hafif<option>6<option>10 en ağır</select>
<button onclick="c.click()">Fotoğraf seç</button><input type=file id=c accept="image/*" capture hidden multiple>
<button id=kaydet onclick="window.kayit=(window.kayit||0)+1">Kaydet</button>
<input id=ara oninput="sonuc.textContent = 'Bulunamadı: ' + this.value"><p id=sonuc></p>
<p style="height:900px"></p><a href="#x">Son bağlantı</a></main>
<button id=yardim style="position:fixed;left:0;bottom:0;width:200px;height:60px">?</button>"""
DUZGUN = BAS + """
<p>Telefona sığan açıklama</p><p>NULL: bilinmeyen değer, IS NULL ile aranır</p><textarea style="position:absolute;width:6px;height:6px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap">kopyalanacak kod</textarea><div style="overflow-x:auto"><table><tr><td style="min-width:700px">Bilerek yana kayan tablo</table></div>
<div title="Uzun ad" style="width:80px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">Üç noktayla kısalan uzun ad</div>
<input type=number id=kg value=12 onwheel="this.blur()">
<select><option>10<option>25<option>50</select>
<button onclick="c.click()">Fotoğraf çek</button><button onclick="g.click()">Fotoğraf seç</button>
<input type=file id=c accept="image/*" capture hidden><input type=file id=g accept="image/*" hidden multiple>
<button id=kaydet onclick="u.textContent='Önce ağırlığı girin'">Kaydet</button><p id=u></p>
<input id=ara oninput="sonuc.textContent = 'Bulunamadı: ' + this.value"><p id=sonuc style="overflow-wrap:anywhere"></p>
<svg width=60 height=20><g role=button tabindex=0 aria-label="Satış tablosu"><rect width=60 height=20 /></g></svg>
<div id=onizleme><table><tr><td>NULL</td></tr></table></div>
<p style="height:900px"></p><a href="#x">Son bağlantı</a><p style="height:80px"></p></main>
<button style="position:fixed;left:0;bottom:0;width:200px;height:60px">?</button>"""


class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class Duzen(unittest.TestCase):
    def bulgular(self, icerik, ek=None):
        with tempfile.TemporaryDirectory() as d, sync_playwright() as p:
            with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
                f.write(icerik)
            s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Sessiz, directory=d))
            threading.Thread(target=s.serve_forever, daemon=True).start()
            t = p.chromium.launch()
            k = Kosu(t, f"http://127.0.0.1:{s.server_port}/", {"bekle_ms": 100, "duzen_diller": ["tr"], "duzen": [""], "duzen_haric": "#onizleme",
                     "bos": [{"ad": "kayıt", "degismez": "() => window.kayit || 0", "gonder": "#kaydet"}],
                     "yok": {"kayma": "açılış ölçümünün sınavı test_ekran_testleri.py'de"}, **(ek or {})})
            k.kos()
            t.close()
            s.shutdown()
            s.server_close()
            return "\n".join(k.bulgu)

    def test_bozuk_sayfada_hepsi_bulunur(self):
        b = self.bulgular(BOZUK)
        for iz in ("artık (tr, 360 px): [doğrulanacak: uzmanla] · null", "ekrandan 140 px", "#dar", "#kg: 12 →", "borg: 6", "çoklu seçim", "galeriden seçme yolu yok",
                   '"Fotoğraf seç" kamerayı açıyor', "#yardim şunu örtüyor", "hiç dokunulmadan kaydedildi", "uzun sözcük taşması (tr, 360 px): #sonuc \"Bulunamadı: WWW"):
            self.assertIn(iz, b)

    def test_duzgun_sayfada_bulgu_yok(self):
        self.assertEqual(self.bulgular(DUZGUN), "")

    def test_denetlenemeyen_cek_sec_dugmesi_sessiz_gecilmez(self):
        """27 Aralık 2026: tıklama hatası yutuluyordu; denetim hiç yapılmamışken bölüm yeşildi."""
        ortu = '<div style="position:fixed;inset:0;z-index:9"></div>'
        b = self.bulgular(BAS + '<button onclick="g.click()">Fotoğraf seç</button><input type=file id=g accept="image/*" hidden multiple>' + ortu + "</main>", self.YALNIZ_DUZEN)
        self.assertIn('"Fotoğraf seç" denetlenemedi', b)
        # kendi kamera ekranını açan düğme dosya seçici açmaz: bulgu değildir; kapanan ekranın öteki düğmesi de
        b = self.bulgular(BAS + '<div id=k><button onclick="k.hidden=true;v.hidden=false">Fotoğraf çek</button><button>Galeriden dosya seç</button></div><p id=v hidden>Kamera ekranı</p></main>', self.YALNIZ_DUZEN)
        self.assertNotIn("çek/seç", b)

    YALNIZ_DUZEN = {"bos": [], "yok": {"kayma": "ayrı sınanır", "bos": "formu olmayan sayfa"}}

    def test_acilista_gorunen_hata_kutusu_kirmizidir(self):
        """AD-06 (24 Aralık 2026): betik yüklenemeyen ekran, hatayı kutuya yazıp boş kaldığı hâlde test yeşildi."""
        for kutu, iz in (('<div class="hata" id="hata" role="alert">OrtakMetin is not defined</div>', '#hata "OrtakMetin is not defined"'),
                         ('<p class="form-hata">Sunucuya ulaşılamadı</p>', 'p.form-hata "Sunucuya ulaşılamadı"'),
                         ('<div class="error-banner">Could not load</div>', 'div.error-banner "Could not load"'),
                         ('<div class="alert danger">Liste alınamadı</div>', 'div.alert.danger "Liste alınamadı"'),
                         ('<p class="bos">Yüklenemedi: Failed to fetch</p>', 'p.bos "Yüklenemedi: Failed to fetch"'),
                         ('<p class="bos">OrtakMetin is not defined</p>', 'p.bos "OrtakMetin is not defined"')):
            b = self.bulgular(BAS + "<h1>Tanımlar</h1>" + kutu + "</main>", self.YALNIZ_DUZEN)
            self.assertIn("hata kutusu (tr, 360 px): " + iz, b)
            self.assertEqual(b.count("hata kutusu"), 1, "aynı kutu her genişlikte yeniden yazılmaz")

    def test_gizli_bos_ya_da_bilerek_gosterilen_kutu_sayilmaz(self):
        sayfa = BAS + """<h1>Tanımlar</h1><div class="hata" role="alert" hidden>Kaydedilemedi</div><div class="hata" style="visibility:hidden">Eski ileti</div>
<p class="hata" role="alert"></p><input class="error" value="x"><p class="hata-payi">Hata payı %5</p><h2 id="hatalar">Hatalar</h2>
<pre>ReferenceError: x is not defined</pre><p>NameError: name 'x' is not defined</p>
<div id=onizleme><p class="hata">Örnek: hatalı satır böyle görünür</p></div></main>"""
        self.assertEqual(self.bulgular(sayfa, self.YALNIZ_DUZEN), "")
        self.assertEqual(self.bulgular(BAS + '<p class="hata" id=ornek>Bilerek gösterilen örnek</p></main>', {**self.YALNIZ_DUZEN, "hata_haric": "#ornek"}), "")


if __name__ == "__main__":
    unittest.main()
