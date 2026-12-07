"""tara.py kurallarının testleri: hata defterindeki korumalar gerçekten yakalıyor mu?

Her test geçici bir git deposu kurar, içine bilerek hatalı dosya koyar ve kuralın bulgu verdiğini, doğru dosyanın ise
temiz geçtiğini görür. "Kalan yok" diyen bir taramaya güvenmeden önce onu bozup yakaladığını görmek gerekir
(hata defteri: "İngilizce taraması Türkçe harfsiz metni kaçırdı").

Çalıştırma: python3 -m unittest araclar/guvenlik/test_tara.py
"""
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tara  # noqa: E402


def depo_kur(dosyalar):
    d = tempfile.mkdtemp(prefix='tara-test-')
    for yol, icerik in dosyalar.items():
        tam = os.path.join(d, yol)
        os.makedirs(os.path.dirname(tam), exist_ok=True)
        with open(tam, 'w', encoding='utf-8', newline='') as f:
            f.write(icerik)
    subprocess.run(['git', 'init', '-q'], cwd=d, check=True)
    subprocess.run(['git', 'add', '-A'], cwd=d, check=True)
    return d


def kurallar(dosyalar):
    _, B = tara.tara(depo_kur(dosyalar))
    return {(k, y) for _, k, _, y in B}


class CmdTurkce(unittest.TestCase):
    def test_turkce_yol_yakalanir(self):
        r = kurallar({'Baslat.cmd': '@echo off\r\ncd /d "D:\\İndirilenler\\uygulama"\r\n'})
        self.assertIn(('cmd-turkce', 'Baslat.cmd:2'), r)

    def test_yorum_satiri_serbest(self):
        r = kurallar({'Baslat.cmd': '@echo off\r\nrem Yerel ağa açar\r\n:: Türkçe açıklama\r\ncd /d "%~dp0"\r\n'})
        self.assertFalse([x for x in r if x[0] == 'cmd-turkce'])

    def test_bat_uzantisi_da(self):
        r = kurallar({'kur.bat': 'echo Kurulum başladı\r\n'})
        self.assertIn(('cmd-turkce', 'kur.bat:1'), r)


class PsBrotli(unittest.TestCase):
    def test_br_yakalanir(self):
        r = kurallar({'denetim.ps1': "$r = Invoke-WebRequest $u -Headers @{ 'Accept-Encoding' = 'gzip, br' }\n"})
        self.assertIn(('ps-brotli', 'denetim.ps1:1'), r)

    def test_yalniz_gzip_serbest(self):
        r = kurallar({'denetim.ps1': "$r = Invoke-WebRequest $u -Headers @{ 'Accept-Encoding' = 'gzip' }\n"})
        self.assertFalse([x for x in r if x[0] == 'ps-brotli'])


if __name__ == '__main__':
    unittest.main()
