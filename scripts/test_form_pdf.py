"""Form PDF'leri (public/dosya/*.pdf): rehber adresi tıklanır mı, hedef rehber var mı, belge bilgisi tek biçimde mi?

Çalıştırma: python3 -m unittest scripts/test_form_pdf.py   (pypdf)
Düzeltme: python3 scripts/pdf_baglanti.py   (üreticiler sonlarında kendileri çağırır)
"""
import re
import unittest
from pathlib import Path
from pypdf import PdfReader

KOK = Path(__file__).resolve().parent.parent
PDF = sorted((KOK / 'public/dosya').glob('*.pdf'))
ADRES = re.compile(r'^https://ysfdurak\.com/(tr/rehber|en/guides)/([a-z0-9-]+)/$')
METINDE = re.compile(r'ysfdurak\.com/(?:tr/rehber|en/guides)/[a-z0-9-]+')   # sayfada düz yazılı rehber adresi


def baglantilar(sayfa):
    return [a.get_object()['/A']['/URI'] for a in (sayfa.get('/Annots') or []) if a.get_object().get('/Subtype') == '/Link' and '/A' in a.get_object() and '/URI' in a.get_object()['/A']]


class FormPdf(unittest.TestCase):
    def test_sayi(self):
        self.assertEqual(len(PDF), 30)

    def test_rehber_adresi_tiklanir_ve_rehber_var(self):
        for yol in PDF:
            r = PdfReader(yol)
            hepsi = [u for s in r.pages for u in baglantilar(s)]
            self.assertTrue(hepsi, f'{yol.name}: tıklanır rehber adresi yok (python3 scripts/pdf_baglanti.py)')
            for u in hepsi:
                m = ADRES.match(u)
                self.assertTrue(m, f'{yol.name}: beklenmeyen bağlantı {u}')
                kaynak = KOK / 'src/pages' / m.group(1) / f'{m.group(2)}.md'
                self.assertTrue(kaynak.exists(), f'{yol.name}: {u} için rehber dosyası yok')
                self.assertIn(yol.name, kaynak.read_text(encoding='utf-8'), f'{yol.name}: bağlandığı rehber ({kaynak.name}) bu formu indirmeye sunmuyor')
            # Metinde adres geçen her sayfada bağlantı da olmalı
            for no, s in enumerate(r.pages, 1):
                if METINDE.search(s.extract_text() or ''):
                    self.assertTrue(baglantilar(s), f'{yol.name} s{no}: adres yazılı ama tıklanır değil')

    def test_belge_bilgisi(self):
        for yol in PDF:
            b = PdfReader(yol).metadata
            self.assertTrue((b.title or '').strip(), f'{yol.name}: başlık boş')
            self.assertNotIn('Yusuf Durak', f'{b.title} {b.author}', f'{yol.name}: belge bilgisinde kişi adı')
            self.assertEqual(b.author, 'ysfdurak.com', yol.name)
            self.assertRegex(b.subject or '', ADRES, yol.name)
            self.assertEqual((b.subject or '').startswith('https://ysfdurak.com/en/'), yol.name.endswith('-worksheet.pdf') , f'{yol.name}: dil ile adres uyumsuz')


if __name__ == '__main__':
    unittest.main()
