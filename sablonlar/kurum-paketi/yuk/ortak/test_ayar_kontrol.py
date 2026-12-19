"""ayar_kontrol.py: yük testi kap ayarı ↔ projenin compose dosyası (Pusula 9 Aralık 2026 vakası)."""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ayar_kontrol as ak  # noqa: E402

CANLI = """name: pusula
services:
  pusula:
    image: pusula
    environment:
      NODE_OPTIONS: --max-old-space-size=768
    mem_limit: 1g
  yedek:
    image: alpine
    mem_limit: 256m
"""


class AyarKontrol(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.d, 'pusula-is-takip', 'deploy'))
        os.makedirs(os.path.join(self.d, 'emanet', 'kurulum'))
        open(os.path.join(self.d, 'pusula-is-takip', 'deploy', 'docker-compose.ortak.yml'), 'w').write(CANLI)
        open(os.path.join(self.d, 'emanet', 'kurulum', 'compose.yml'), 'w').write('services:\n  emanet:\n    mem_limit: "768m"\n')

    def test_pusula_eski_ayari_yakalanir(self):
        # 9 Aralık: test 512m ve NODE_OPTIONS'sız, canlı 1g + 768
        fark, _ = ak.denetle({'pusula': {'depo': 'ysfdurak/pusula-is-takip', 'kap': 'pusula', 'mem': '512m', 'env': {}}}, self.d)
        self.assertEqual(len(fark), 2, fark)
        self.assertIn('bellek', fark[0])
        self.assertIn('Node yığını', fark[1])

    def test_ayni_ayar_temiz(self):
        k = {'depo': 'ysfdurak/pusula-is-takip', 'kap': 'pusula', 'mem': '1g', 'env': {'NODE_OPTIONS': '--max-old-space-size=768'}}
        self.assertEqual(ak.denetle({'pusula': k}, self.d), ([], []))

    def test_kurum_kaydi_kurulum_dosyasina_bakar(self):
        fark, ok = ak.denetle({'emanet-kurum': {'depo': 'ysfdurak/emanet', 'kap': 'emanet', 'mem': '512m'}}, self.d)
        self.assertEqual(ok, [])
        self.assertIn('kurulum/compose.yml', fark[0])

    def test_dosya_yoksa_okunamadi_fark_degil(self):
        fark, ok = ak.denetle({'x': {'depo': 'ysfdurak/yok', 'mem': '1g'}}, self.d)
        self.assertEqual(fark, [])
        self.assertEqual(len(ok), 1)

    def test_birim_cevirme(self):
        self.assertEqual([ak.mb('1g'), ak.mb('768m'), ak.mb('2G'), ak.mb('512M')], [1024, 768, 2048, 512])


if __name__ == '__main__':
    unittest.main()


class McpKatmani(unittest.TestCase):
    """MCP turu, 19 Aralık 2026: gece yük testi hiçbir projede MCP ucuna istek atmıyordu."""
    def test_mcpli_her_demo_projesinde_mcp_yuku_ya_da_gerekceli_muafiyet(self):
        kok = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
        env = json.load(open(os.path.join(kok, 'araclar/portfoy/envanter.json')))['depolar']
        proj = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'projeler.json')))['projeler']
        eksik = [k for k, v in proj.items() if not k.endswith('-kurum') and 'MCP' in env.get(v['depo'].split('/')[1], {}).get('surumler', [])
                 and not v.get('mcp') and not v.get('mcp_muaf')]
        self.assertEqual(eksik, [], 'MCP sürümü olan projeye projeler.json\'da "mcp" (araçlar) ya da gerekçeli "mcp_muaf" yaz')
        for k, v in proj.items():
            if v.get('mcp'):
                self.assertTrue(v['mcp'].get('araclar'), k)
