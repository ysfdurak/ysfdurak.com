"""Önizlemede ve yerel denemede güvenilir tıklama (hata defteri: "Önizlemede tıklamalar çalışmıyordu").

Artifact önizlemesi gibi çerçeveli ya da üstü örtülü sayfalarda Playwright'ın fare tıklaması uygulamanın dinleyicisine
ulaşmayabilir; aynı yolu tekrarlamak zaman kaybıdır. tikla():
  1. Playwright tıklaması dener (kısa zaman aşımıyla);
  2. sayfa değişmediyse öğeyi sayfa içinden tıklar (el.click());
  3. hangi yolun işe yaradığını döndürür: 'playwright', 'js' ya da 'etkisiz' (ikisi de sayfayı değiştirmedi).
Sonuç her zaman sayfadan okunur (DOM özeti), ekran görüntüsüne güvenilmez.

Kullanım:
    from araclar.onizleme.tikla import tikla      # ya da sys.path'e bu klasörü ekleyip: from tikla import tikla
    yol = tikla(sayfa, 'button:has-text("Kaydet")')
"""
OZET_JS = "() => location.href + '\\u0001' + document.body.innerHTML.length + '\\u0001' + document.body.innerText"


def tikla(sayfa, secici, bekle_ms=300, zaman_asimi_ms=2000):
    once = sayfa.evaluate(OZET_JS)
    try:
        sayfa.click(secici, timeout=zaman_asimi_ms)
        sayfa.wait_for_timeout(bekle_ms)
        if sayfa.evaluate(OZET_JS) != once:
            return 'playwright'
    except Exception:
        pass  # örtülü öğe ya da çerçeve: Playwright tıklaması ulaşmadı
    sayfa.eval_on_selector(secici, 'el => el.click()')
    sayfa.wait_for_timeout(bekle_ms)
    return 'js' if sayfa.evaluate(OZET_JS) != once else 'etkisiz'
