"""Eşitlik testinin Python yarısı: kos(P, vakalar) her vaka için esitlik-kos.mjs ile aynı alanları aynı adlarla üretir.
P: ice_aktarma modülü (eski sürümle taban karşılaştırması için de kullanılır; olmayan işlev atlanır)."""


def _dene(P, f):
    try:
        return f()
    except P.IceAktarmaHatasi as e:
        return {'hata': e.kod, 'ayrinti': e.ayrinti}
    except Exception as e:  # çökme: test bunu ayrıca sayar
        return {'cokme': repr(e)}


def kos(P, vakalar):
    cikti = []
    for v in vakalar:
        girdi = bytes.fromhex(v['hex']) if 'hex' in v else v['metin']
        metin = _dene(P, lambda: {'metin': girdi, 'kodlama': 'metin'} if isinstance(girdi, str) else P.metin_coz(girdi))
        c = {'no': v['no'], 'kodlama': metin.get('kodlama', metin)}
        s = v.get('secenekler') or {}
        c['tablo'] = _dene(P, lambda: P.tablo_oku(girdi, **s))
        if isinstance(metin.get('metin'), str):
            def ayir():
                satirlar, a = P.satirlara_ayir(metin['metin'])
                return {'satirlar': satirlar, 'ayrac': a}
            c['ayir'] = _dene(P, ayir)
            if hasattr(P, 'ayrac_sec'):
                c['sec'] = _dene(P, lambda: P.ayrac_sec(metin['metin']))
            if hasattr(P, 'uyari_metni') and 'uyarilar' in c['tablo']:
                c['metinler'] = [P.uyari_metni(u) for u in c['tablo']['uyarilar']]
        cikti.append(c)
    return cikti
