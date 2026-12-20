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
<div id=onizleme><table><tr><td>NULL</td></tr></table></div>
<p style="height:900px"></p><a href="#x">Son bağlantı</a><p style="height:80px"></p></main>
<button style="position:fixed;left:0;bottom:0;width:200px;height:60px">?</button>"""


class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class Duzen(unittest.TestCase):
    def bulgular(self, icerik):
        with tempfile.TemporaryDirectory() as d, sync_playwright() as p:
            with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
                f.write(icerik)
            s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Sessiz, directory=d))
            threading.Thread(target=s.serve_forever, daemon=True).start()
            t = p.chromium.launch()
            k = Kosu(t, f"http://127.0.0.1:{s.server_port}/", {"bekle_ms": 100, "duzen_diller": ["tr"], "duzen": [""], "duzen_haric": "#onizleme",
                     "bos": [{"ad": "kayıt", "degismez": "() => window.kayit || 0", "gonder": "#kaydet"}],
                     "yok": {"kayma": "açılış ölçümünün sınavı test_ekran_testleri.py'de"}})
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


if __name__ == "__main__":
    unittest.main()
