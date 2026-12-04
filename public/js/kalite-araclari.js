// Kalite rehberlerindeki sayfa içi araçlar: FMEA RPN hesaplayıcı, 8D formu, balık kılçığı + 5 Neden.
// Veri yalnız bu tarayıcıda (localStorage) tutulur; sunucuya hiçbir şey gönderilmez.
// İşaretleme: <div class="ka" data-arac="rpn|8d|5neden"></div>
(function () {
  'use strict';

  // ---------- ortak yardımcılar ----------
  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      if (k === 'text') n.textContent = attrs[k];
      else if (k === 'class') n.className = attrs[k];
      else if (k.slice(0, 2) === 'on') n.addEventListener(k.slice(2), attrs[k]);
      else n.setAttribute(k, attrs[k]);
    });
    (kids || []).forEach(function (c) { if (c != null) n.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return n;
  }
  function oku(anahtar) { try { return JSON.parse(localStorage.getItem(anahtar) || 'null'); } catch (e) { return null; } }
  function yaz(anahtar, v) { try { localStorage.setItem(anahtar, JSON.stringify(v)); } catch (e) { /* gizli mod: sessizce geç */ } }
  function csvIndir(ad, satirlar) {
    var metin = '﻿' + satirlar.map(function (s) {
      return s.map(function (h) { h = String(h == null ? '' : h); return /[;"\n]/.test(h) ? '"' + h.replace(/"/g, '""') + '"' : h; }).join(';');
    }).join('\r\n');
    var a = el('a', { href: URL.createObjectURL(new Blob([metin], { type: 'text/csv;charset=utf-8' })), download: ad });
    document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
  }
  function yazdir(kok, icerik) {
    var baski = el('div', { id: 'ka-baski' }, [icerik]);
    document.body.appendChild(baski); document.body.classList.add('ka-yazdir');
    var bitir = function () { document.body.classList.remove('ka-yazdir'); baski.remove(); window.removeEventListener('afterprint', bitir); };
    window.addEventListener('afterprint', bitir);
    window.print();
  }
  function dugme(metin, fn, birincil) { return el('button', { type: 'button', class: 'btn kucuk' + (birincil ? ' primary' : ''), onclick: fn, text: metin }); }
  function alan(etiket, girdi, ipucu) {
    return el('label', { class: 'ka-alan' }, [el('span', { class: 'ka-etiket', text: etiket }), girdi, ipucu ? el('span', { class: 'ka-ipucu', text: ipucu }) : null]);
  }
  function kabuk(kok, baslik, aciklama) {
    kok.replaceChildren();
    kok.appendChild(el('div', { class: 'ka-baslik' }, [el('strong', { text: baslik }), el('span', { text: aciklama })]));
    var govde = el('div', { class: 'ka-govde' }); kok.appendChild(govde);
    kok.appendChild(el('p', { class: 'ka-not', text: 'Girdiğin bilgiler yalnız bu tarayıcıda saklanır, hiçbir yere gönderilmez.' }));
    return govde;
  }
  function tablo(basliklar, satirlar) {
    return el('table', null, [
      el('thead', null, [el('tr', null, basliklar.map(function (b) { return el('th', { text: b }); }))]),
      el('tbody', null, satirlar.map(function (s) { return el('tr', null, s.map(function (h) { return el('td', { text: String(h) }); })); }))
    ]);
  }

  // ---------- 1. FMEA RPN hesaplayıcı ----------
  var OLCEK = {
    s: ['1 · Fark edilmez', '2 · Çok küçük rahatsızlık', '3 · Küçük rahatsızlık', '4 · Sonraki adımda düzeltme', '5 · Müşteri fark eder, şikâyet', '6 · İade ya da yeniden gönderim', '7 · Ciddi müşteri şikâyeti, maliyet', '8 · Müşteri kaybı, büyük maliyet', '9 · Güvenlik ya da yasal sorun (uyarılı)', '10 · Güvenlik ya da yasal sorun (uyarısız)'],
    o: ['1 · Neredeyse hiç', '2 · Yılda bir', '3 · Yılda birkaç kez', '4 · Üç ayda bir', '5 · Ayda bir', '6 · Ayda birkaç kez', '7 · Haftada bir', '8 · Haftada birkaç kez', '9 · Her gün', '10 · Her vardiyada'],
    d: ['1 · Sistem kesin engeller (ör. zorunlu barkod)', '2 · Otomatik kontrol hemen yakalar', '3 · Otomatik kontrol sonradan yakalar', '4 · Her üründe ölçüm (ör. tartım)', '5 · Her üründe gözle kontrol', '6 · Gözle kontrol, yoğunlukta atlanabilir', '7 · Rastgele örnekleme', '8 · Yalnız müşteri bildirirse', '9 · Kontrol var ama bu hatayı görmez', '10 · Kontrol yok']
  };
  var RPN_ORNEK = [
    { adim: 'Ürünü al', hata: 'Yanlış ürün', etki: 'Müşteriye yanlış ürün, iade', s: 7, neden: 'Benzer ambalajlar yan yana', o: 6, kontrol: 'Paketlemede gözle kontrol', d: 6 },
    { adim: 'Ürünü al', hata: 'Eksik adet', etki: 'Eksik teslimat, şikâyet', s: 6, neden: 'Koli içi adet etikette yok', o: 5, kontrol: 'Paketlemede tartım yok', d: 7 },
    { adim: 'Araca koy', hata: 'Hasarlı ürün', etki: 'İade, ürün kaybı', s: 5, neden: 'Ağır ürün hafifin üstünde', o: 4, kontrol: 'Paketlemede gözle kontrol', d: 4 },
    { adim: 'Paketlemeye bırak', hata: 'Yanlış masaya bırakma', etki: 'Gecikme', s: 3, neden: 'Masa numarası görünmüyor', o: 3, kontrol: 'Paketlemeci fark ediyor', d: 2 }
  ];
  function oncelik(s, rpn) {
    if (s >= 9) return { sinif: 'yuksek', metin: 'Yüksek öncelik: şiddet 9–10. RPN ne olursa olsun önlem alın.' };
    if (rpn >= 200) return { sinif: 'yuksek', metin: 'Yüksek öncelik: önlem, sorumlu ve tarih belirleyin.' };
    if (rpn >= 100) return { sinif: 'orta', metin: 'Orta öncelik: önlem planlayın, bir sonraki gözden geçirmede bakın.' };
    return { sinif: 'dusuk', metin: 'Düşük öncelik: mevcut kontrolle izleyin.' };
  }
  function rpnAraci(kok) {
    var ANAHTAR = 'ka-rpn-v1';
    var satirlar = oku(ANAHTAR) || [];
    var govde = kabuk(kok, 'FMEA hesaplayıcı', 'Bir hata türünü puanla, RPN\'i ve önceliği gör, satırları tabloya ekle.');
    var g = {};
    function secim(ad) {
      var s = el('select', { name: ad });
      OLCEK[ad].forEach(function (t, i) { s.appendChild(el('option', { value: String(i + 1), text: t })); });
      s.value = '5'; s.addEventListener('change', hesapla); g[ad] = s; return s;
    }
    function metin(ad, ph) { var i = el('input', { type: 'text', name: ad, placeholder: ph, maxlength: '120' }); g[ad] = i; return i; }
    var sonuc = el('div', { class: 'ka-sonuc', 'aria-live': 'polite' });
    govde.appendChild(el('div', { class: 'ka-izgara' }, [
      alan('Süreç adımı', metin('adim', 'ör. Ürünü al')),
      alan('Hata türü', metin('hata', 'ör. Yanlış ürün')),
      alan('Etki', metin('etki', 'ör. Müşteriye yanlış ürün, iade')),
      alan('Şiddet (Ş)', secim('s'), 'Hata müşteriye ulaşırsa sonucu ne kadar ağır?'),
      alan('Neden', metin('neden', 'ör. Benzer ambalajlar yan yana')),
      alan('Olasılık (O)', secim('o'), 'Bu neden ne sıklıkla hataya yol açıyor?'),
      alan('Mevcut kontrol', metin('kontrol', 'ör. Paketlemede gözle kontrol')),
      alan('Saptanabilirlik (S)', secim('d'), 'Bugünkü kontrol hatayı müşteriden önce yakalar mı? 10 = hiç yakalamaz.')
    ]));
    govde.appendChild(sonuc);
    var tabloKap = el('div', { class: 'table-wrap ka-tablo', role: 'region', 'aria-label': 'FMEA satırları', tabindex: '0' });
    govde.appendChild(el('div', { class: 'ka-dugmeler' }, [
      dugme('Satırı tabloya ekle', ekle, true), dugme('Örneği yükle', function () { satirlar = RPN_ORNEK.slice(); kaydet(); }),
      dugme('Excel\'e indir (CSV)', function () { csvIndir('fmea.csv', csvSatirlari()); }), dugme('Yazdır', function () { yazdir(kok, ozet()); }),
      dugme('Tabloyu temizle', function () { if (!satirlar.length || window.confirm('Tablodaki tüm satırlar silinsin mi?')) { satirlar = []; kaydet(); } })
    ]));
    govde.appendChild(tabloKap);
    function hesapla() {
      var s = +g.s.value, o = +g.o.value, d = +g.d.value, rpn = s * o * d, on = oncelik(s, rpn);
      sonuc.replaceChildren(el('span', { class: 'ka-rpn', text: 'RPN = ' + s + ' × ' + o + ' × ' + d + ' = ' + rpn }), el('span', { class: 'ka-rozet ' + on.sinif, text: on.metin }));
    }
    function ekle() {
      if (!g.hata.value.trim()) { g.hata.focus(); g.hata.setAttribute('aria-invalid', 'true'); return; }
      g.hata.removeAttribute('aria-invalid');
      satirlar.push({ adim: g.adim.value.trim(), hata: g.hata.value.trim(), etki: g.etki.value.trim(), s: +g.s.value, neden: g.neden.value.trim(), o: +g.o.value, kontrol: g.kontrol.value.trim(), d: +g.d.value });
      ['adim', 'hata', 'etki', 'neden', 'kontrol'].forEach(function (k) { g[k].value = ''; });
      kaydet(); g.adim.focus();
    }
    function sirali() { return satirlar.map(function (r, i) { return { r: r, i: i, rpn: r.s * r.o * r.d }; }).sort(function (a, b) { return b.rpn - a.rpn || b.r.s - a.r.s; }); }
    function kaydet() { yaz(ANAHTAR, satirlar); ciz(); }
    function ciz() {
      if (!satirlar.length) { tabloKap.replaceChildren(el('p', { class: 'ka-bos', text: 'Henüz satır yok. Yukarıdan bir hata türü ekle ya da örneği yükle.' })); return; }
      var tb = el('tbody');
      sirali().forEach(function (x) {
        var on = oncelik(x.r.s, x.rpn);
        tb.appendChild(el('tr', null, [
          el('td', null, [el('strong', { text: x.r.hata }), x.r.adim ? el('div', { class: 'ka-kucuk', text: x.r.adim }) : null]),
          el('td', { text: (x.r.etki || '–') + ' (' + x.r.s + ')' }), el('td', { text: (x.r.neden || '–') + ' (' + x.r.o + ')' }),
          el('td', { text: (x.r.kontrol || '–') + ' (' + x.r.d + ')' }),
          el('td', null, [el('span', { class: 'ka-rozet ' + on.sinif, text: String(x.rpn) })]),
          el('td', null, [el('button', { type: 'button', class: 'ka-sil', 'aria-label': x.r.hata + ' satırını sil', text: '×', onclick: function () { satirlar.splice(x.i, 1); kaydet(); } })])
        ]));
      });
      tabloKap.replaceChildren(el('table', null, [el('thead', null, [el('tr', null, ['Hata türü', 'Etki (Ş)', 'Neden (O)', 'Mevcut kontrol (S)', 'RPN', ''].map(function (b) { return el('th', { text: b }); }))]), tb]));
    }
    function csvSatirlari() {
      return [['Süreç adımı', 'Hata türü', 'Etki', 'Ş', 'Neden', 'O', 'Mevcut kontrol', 'S', 'RPN', 'Öncelik']].concat(sirali().map(function (x) {
        return [x.r.adim, x.r.hata, x.r.etki, x.r.s, x.r.neden, x.r.o, x.r.kontrol, x.r.d, x.rpn, oncelik(x.r.s, x.rpn).metin];
      }));
    }
    function ozet() { var c = csvSatirlari(); return el('div', null, [el('h2', { text: 'FMEA tablosu' }), tablo(c[0], c.slice(1))]); }
    hesapla(); ciz();
  }

  // ---------- 2. 8D formu ----------
  var ADIMLAR = [
    ['D0', 'Hazırlık ve acil önlem', '8D gerekli mi? Acil bir tehlike varsa ilk önlem.', 'Şikâyet sayısı ve ürün grubu belli, sebep belli değil: 8D açılır.'],
    ['D1', 'Ekip', 'İşi yapan çalışan dahil 4–6 kişi ve bir sahip.', 'Paketleme vardiya amiri, iki paketlemeci, müşteri hizmetlerinden bir kişi, kargo saha sorumlusu; sahibi depo müdürü.'],
    ['D2', 'Problem tanımı', 'Ne, nerede, ne zaman, ne kadar? Nerede görülmüyor?', 'Cam ve seramikte hasarlı teslim şikâyeti 1 Ekim\'den beri haftada 11 (önce 3). %80\'i B vardiyası; tekstil ve kitapta artış yok.'],
    ['D3', 'Geçici önlem', 'Kök neden bulunana kadar müşteriyi koruyan hızlı önlem ve etkisi.', 'Cam ve seramik ayrı masada çift koli ve ek dolguyla paketleniyor; sevkiyat öncesi sallama kontrolü. Ertesi hafta şikâyet 4.'],
    ['D4', 'Kök neden', 'Neden oluştu? Neden yakalanmadı? Veriyle doğrulama.', 'Oluşma: B vardiyası yeni koli tedarikçisine geçmiş, düşürme testinde 10\'da 6 kırılma (eski koli 1). Yakalanmama: talimatta koli tipi yok, mal kabulde ambalaj kontrolü yok.'],
    ['D5', 'Kalıcı çözüm seçimi', 'Her kök neden için çözüm; küçük ölçekte denendi mi?', 'Kırılabilir ürünlerde eski koli spesifikasyonu; talimata ürün grubuna göre koli tipi; mal kabulde ambalaj spesifikasyon kontrolü.'],
    ['D6', 'Uygulama ve doğrulama', 'D2\'deki aynı ölçüyle sonuç. Geçici önlem ne zaman kaldırıldı?', 'Dört hafta ortalama haftada 2 şikâyet. Çift koli kaldırıldı, bir hafta daha izlendi, artış yok.'],
    ['D7', 'Tekrarı önleme', 'Talimat, şartname, eğitim, FMEA güncellemesi; diğer alanlar.', 'Diğer iki depoda koli kontrolü; ambalaj değişikliği kalite onayına bağlandı; paketleme FMEA\'sına "uygun olmayan koli" satırı.'],
    ['D8', 'Kapanış ve takdir', 'Sonuç kiminle paylaşıldı, rapor nerede?', 'Sonuç ekip ve müdürle paylaşıldı, ekip aylık toplantıda anıldı, rapor kalite klasöründe.']
  ];
  function sekizDAraci(kok) {
    var ANAHTAR = 'ka-8d-v1';
    var veri = oku(ANAHTAR) || {};
    var govde = kabuk(kok, '8D formu', 'Kendi sorununla adımları doldur; eksik ya da riskli adımları form uyarır.');
    var baslik = el('input', { type: 'text', maxlength: '120', placeholder: 'ör. Cam ve seramikte hasarlı koli şikâyeti' });
    baslik.value = veri.baslik || '';
    govde.appendChild(alan('8D konusu', baslik));
    var durum = el('div', { class: 'ka-sonuc', 'aria-live': 'polite' });
    var kutular = {};
    var liste = el('ol', { class: 'ka-8d' });
    ADIMLAR.forEach(function (a) {
      var t = el('textarea', { rows: '2', maxlength: '1500', placeholder: a[2] });
      t.value = veri[a[0]] || ''; kutular[a[0]] = t;
      t.addEventListener('input', kaydet);
      liste.appendChild(el('li', null, [el('label', null, [el('span', { class: 'ka-8d-no', text: a[0] }), el('span', { class: 'ka-etiket', text: a[1] }), t])]));
    });
    baslik.addEventListener('input', kaydet);
    govde.appendChild(durum); govde.appendChild(liste);
    govde.appendChild(el('div', { class: 'ka-dugmeler' }, [
      dugme('Örneği doldur', function () { baslik.value = 'Cam ve seramikte hasarlı koli şikâyeti'; ADIMLAR.forEach(function (a) { kutular[a[0]].value = a[3]; }); kaydet(); }),
      dugme('Excel\'e indir (CSV)', function () { csvIndir('8d.csv', csvSatirlari()); }, true), dugme('Yazdır', function () { yazdir(kok, ozet()); }),
      dugme('Formu temizle', function () { if (window.confirm('Form temizlensin mi?')) { baslik.value = ''; ADIMLAR.forEach(function (a) { kutular[a[0]].value = ''; }); kaydet(); } })
    ]));
    function dolu(k) { return kutular[k].value.trim().length > 0; }
    function uyarilar() {
      var u = [];
      if ((dolu('D4') || dolu('D5')) && !dolu('D3')) u.push('D3 boş: kök neden aranırken müşteri neyle korunuyor?');
      if (dolu('D4') && !/yakalan|kontrol|fark ed/i.test(kutular.D4.value)) u.push('D4\'te "neden yakalanmadı?" sorusu cevapsız görünüyor.');
      if (dolu('D4') && /insan hatası|dikkatsiz|ihmal/i.test(kutular.D4.value)) u.push('D4 "insan hatası"nda kalmış: sistem bu hataya neden izin verdi?');
      if ((dolu('D7') || dolu('D8')) && !dolu('D6')) u.push('D6 boş: etkisi ölçülmeden 8D kapanmaz.');
      if (dolu('D6') && !/\d/.test(kutular.D6.value)) u.push('D6\'da sayı yok: D2\'deki ölçüyle karşılaştırın.');
      return u;
    }
    function kaydet() {
      var v = { baslik: baslik.value }; ADIMLAR.forEach(function (a) { v[a[0]] = kutular[a[0]].value; }); yaz(ANAHTAR, v); ciz();
    }
    function ciz() {
      var n = ADIMLAR.filter(function (a) { return dolu(a[0]); }).length, u = uyarilar();
      durum.replaceChildren(el('span', { class: 'ka-rpn', text: n + ' / 9 adım dolu' }));
      if (u.length) u.forEach(function (m) { durum.appendChild(el('span', { class: 'ka-rozet orta', text: m })); });
      else if (n === 9) durum.appendChild(el('span', { class: 'ka-rozet dusuk', text: 'Bütün adımlar dolu.' }));
    }
    function csvSatirlari() { return [['Adım', 'Başlık', 'İçerik'], ['', '8D konusu', baslik.value]].concat(ADIMLAR.map(function (a) { return [a[0], a[1], kutular[a[0]].value]; })); }
    function ozet() {
      var d = el('div', null, [el('h2', { text: '8D raporu: ' + (baslik.value || 'konu girilmedi') })]);
      ADIMLAR.forEach(function (a) { d.appendChild(el('h3', { text: a[0] + ' · ' + a[1] })); d.appendChild(el('p', { text: kutular[a[0]].value || '–' })); });
      return d;
    }
    ciz();
  }

  // ---------- 3. Balık kılçığı + 5 Neden ----------
  var DALLAR = [['insan', 'İnsan'], ['makine', 'Makine'], ['yontem', 'Yöntem'], ['malzeme', 'Malzeme'], ['olcum', 'Ölçüm'], ['cevre', 'Çevre']];
  var BK_ORNEK = {
    problem: 'Reach truck\'lar raf ayaklarına ayda 4 kez çarpıyor',
    insan: 'Yeni operatörler\nEğitim 1 gün', makine: 'Geri vites uyarısı arızalı', yontem: 'Toplama listesi koridoru iki kez gezdiriyor',
    malzeme: 'Taşan palet', olcum: 'Hafif çarpmalar kaydedilmiyor', cevre: 'C ve D girişleri dar\nKoridor girişi loş',
    zincir: ['Koridora girerken dönüş yarıçapı yetmiyor, araç ayağa sürtüyor', 'C ve D girişlerinde ana koridor 40 cm dar', 'Girişlerin önüne geçici palet alanı çizildi', 'Geçici alanlar takip edilmiyor, kapanış adımı yok', 'Yerleşim değişikliği sözlü yapılıyor, kayıt ve gözden geçirme tarihi yok'],
    dogrulandi: true, kanit: '12 çarpmanın 9\'u C ve D girişlerinde; deneyimli operatörler de çarpmış',
    onlem: 'Geçici alanı kaldır (hemen); yerleşim değişikliğini kayda, tarihe ve İSG onayına bağla (kalıcı)'
  };
  function besNedenAraci(kok) {
    var ANAHTAR = 'ka-5neden-v1';
    var veri = oku(ANAHTAR) || { zincir: [] };
    var govde = kabuk(kok, 'Balık kılçığı ve 5 Neden', 'Olası nedenleri altı dala yaz, en güçlü olandan "neden?" diye sorarak kök nedene in.');
    var g = {};
    g.problem = el('input', { type: 'text', maxlength: '140', placeholder: 'ör. Reach truck\'lar raf ayaklarına ayda 4 kez çarpıyor' });
    govde.appendChild(alan('Problem (ölçülebilir, kişiden bağımsız)', g.problem));
    var dallar = el('div', { class: 'ka-izgara ka-dallar' });
    DALLAR.forEach(function (d) {
      g[d[0]] = el('textarea', { rows: '2', maxlength: '600', placeholder: 'Her satıra bir olası neden' });
      dallar.appendChild(alan(d[1], g[d[0]]));
    });
    govde.appendChild(dallar);
    var sema = el('div', { class: 'ka-balik', role: 'img' });
    govde.appendChild(sema);
    govde.appendChild(el('h4', { class: 'ka-ara', text: '5 Neden zinciri' }));
    var zincirKap = el('ol', { class: 'ka-zincir' });
    govde.appendChild(zincirKap);
    g.dogrulandi = el('input', { type: 'checkbox' });
    g.kanit = el('input', { type: 'text', maxlength: '200', placeholder: 'ör. 12 çarpmanın 9\'u C ve D girişlerinde' });
    g.onlem = el('input', { type: 'text', maxlength: '200', placeholder: 'Kök nedeni ortadan kaldıran önlem' });
    govde.appendChild(el('label', { class: 'ka-onay' }, [g.dogrulandi, ' Seçilen neden veriyle doğrulandı']));
    govde.appendChild(el('div', { class: 'ka-izgara' }, [alan('Kanıt (hangi veri?)', g.kanit), alan('Önlem', g.onlem)]));
    var durum = el('div', { class: 'ka-sonuc', 'aria-live': 'polite' });
    govde.appendChild(durum);
    govde.appendChild(el('div', { class: 'ka-dugmeler' }, [
      dugme('Örneği yükle', function () { veri = JSON.parse(JSON.stringify(BK_ORNEK)); doldur(); kaydet(); }),
      dugme('Excel\'e indir (CSV)', function () { csvIndir('kok-neden.csv', csvSatirlari()); }, true), dugme('Yazdır', function () { yazdir(kok, ozet()); }),
      dugme('Temizle', function () { if (window.confirm('Çalışma temizlensin mi?')) { veri = { zincir: [] }; doldur(); kaydet(); } })
    ]));
    var ekleDugme = dugme('+ Bir neden daha sor', function () { if (sorular.length < 7) { yeniSoru(''); etiketle(); sorular[sorular.length - 1].inp.focus(); } });
    zincirKap.after(ekleDugme);
    var sorular = [];
    function yeniSoru(v) {
      var i = sorular.length, inp = el('input', { type: 'text', maxlength: '200', placeholder: 'Cevap' }), soru = el('span', { class: 'ka-soru' });
      inp.value = v || '';
      inp.addEventListener('input', function () { veri.zincir[i] = inp.value; kaydet(); etiketle(); });
      sorular.push({ inp: inp, soru: soru });
      zincirKap.appendChild(el('li', null, [soru, inp]));
      ekleDugme.hidden = sorular.length >= 7;
    }
    function etiketle() {
      sorular.forEach(function (q, i) { var once = i === 0 ? (g.problem.value.trim() || 'Problem') : (sorular[i - 1].inp.value.trim() || '…'); q.soru.textContent = 'Neden: ' + once + '?'; });
    }
    function zincirCiz() {
      zincirKap.replaceChildren(); sorular = [];
      var n = Math.max(5, veri.zincir.length);
      for (var i = 0; i < n; i++) yeniSoru(veri.zincir[i]);
      etiketle();
    }
    function liste(ad) { return (veri[ad] || '').split('\n').map(function (s) { return s.trim(); }).filter(Boolean); }
    function semaCiz() {
      sema.replaceChildren();
      sema.setAttribute('aria-label', 'Balık kılçığı: ' + (veri.problem || 'problem girilmedi'));
      var ust = el('div', { class: 'ka-balik-sira' }), alt = el('div', { class: 'ka-balik-sira' });
      DALLAR.forEach(function (d, i) {
        var ul = el('ul'); liste(d[0]).forEach(function (s) { ul.appendChild(el('li', { text: s })); });
        if (!ul.children.length) ul.appendChild(el('li', { class: 'ka-bos', text: '–' }));
        (i < 3 ? ust : alt).appendChild(el('div', { class: 'ka-kilcik' }, [el('strong', { text: d[1] }), ul]));
      });
      sema.appendChild(ust);
      sema.appendChild(el('div', { class: 'ka-omurga' }, [el('span', { class: 'ka-bas', text: veri.problem || 'Problem' })]));
      sema.appendChild(alt);
    }
    function kokNeden() { var z = veri.zincir.filter(function (s) { return s && s.trim(); }); return z.length ? z[z.length - 1] : ''; }
    function durumCiz() {
      var k = kokNeden(), n = veri.zincir.filter(function (s) { return s && s.trim(); }).length;
      durum.replaceChildren(el('span', { class: 'ka-rpn', text: k ? 'Kök neden adayı: ' + k : 'Zinciri doldurdukça son cevap kök neden adayı olur.' }));
      if (k && /insan hatası|dikkatsiz|ihmal|unuttu/i.test(k)) durum.appendChild(el('span', { class: 'ka-rozet orta', text: 'İnsan hatasında durma: sistem bu hataya neden izin verdi?' }));
      if (k && /hava|yağmur|şans|tesadüf/i.test(k)) durum.appendChild(el('span', { class: 'ka-rozet orta', text: 'Kontrol dışı bir nedende durma: bir neden daha sor.' }));
      if (k && n < 3) durum.appendChild(el('span', { class: 'ka-rozet orta', text: 'Zincir kısa: belirtiyi değil nedeni bulduğundan emin ol.' }));
      if (k && !veri.dogrulandi) durum.appendChild(el('span', { class: 'ka-rozet orta', text: 'Henüz doğrulanmadı: veriyle desteklenmeden kök neden sayılmaz.' }));
      if (k && veri.dogrulandi && !veri.onlem) durum.appendChild(el('span', { class: 'ka-rozet orta', text: 'Önlem boş: kök nedeni ortadan kaldıracak önlemi yaz.' }));
      if (k && veri.dogrulandi && veri.onlem && n >= 3) durum.appendChild(el('span', { class: 'ka-rozet dusuk', text: 'Doğrulanmış kök neden ve önlem hazır. Önlemden sonra aynı ölçüye tekrar bak.' }));
    }
    function doldur() {
      ['problem', 'kanit', 'onlem'].concat(DALLAR.map(function (d) { return d[0]; })).forEach(function (k) { g[k].value = veri[k] || ''; });
      g.dogrulandi.checked = !!veri.dogrulandi; veri.zincir = veri.zincir || [];
      zincirCiz(); semaCiz(); durumCiz();
    }
    function kaydet() {
      ['problem', 'kanit', 'onlem'].concat(DALLAR.map(function (d) { return d[0]; })).forEach(function (k) { veri[k] = g[k].value; });
      veri.dogrulandi = g.dogrulandi.checked;
      while (veri.zincir.length && !veri.zincir[veri.zincir.length - 1]) veri.zincir.pop();
      yaz(ANAHTAR, veri); semaCiz(); durumCiz();
    }
    Object.keys(g).forEach(function (k) { g[k].addEventListener(k === 'dogrulandi' ? 'change' : 'input', kaydet); });
    g.problem.addEventListener('input', function () { etiketle(); });
    function csvSatirlari() {
      var r = [['Bölüm', 'Madde', 'İçerik'], ['Problem', '', veri.problem || '']];
      DALLAR.forEach(function (d) { liste(d[0]).forEach(function (s) { r.push(['Balık kılçığı', d[1], s]); }); });
      veri.zincir.forEach(function (s, i) { if (s) r.push(['5 Neden', String(i + 1) + '. neden', s]); });
      r.push(['Sonuç', 'Kök neden', kokNeden()], ['Sonuç', 'Veriyle doğrulandı', veri.dogrulandi ? 'Evet' : 'Hayır'], ['Sonuç', 'Kanıt', veri.kanit || ''], ['Sonuç', 'Önlem', veri.onlem || '']);
      return r;
    }
    function ozet() {
      var d = el('div', null, [el('h2', { text: 'Kök neden analizi: ' + (veri.problem || 'problem girilmedi') })]);
      var kopya = sema.cloneNode(true); d.appendChild(kopya);
      var c = csvSatirlari(); d.appendChild(tablo(c[0], c.slice(1).filter(function (s) { return s[0] !== 'Balık kılçığı'; })));
      return d;
    }
    doldur();
  }

  var ARACLAR = { rpn: rpnAraci, '8d': sekizDAraci, '5neden': besNedenAraci };
  function baslat() {
    document.querySelectorAll('.ka[data-arac]').forEach(function (k) { var f = ARACLAR[k.getAttribute('data-arac')]; if (f) f(k); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', baslat); else baslat();
})();
