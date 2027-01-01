// Kalite rehberlerindeki sayfa içi araçlar: FMEA RPN hesaplayıcı, 8D formu, balık kılçığı + 5 Neden.
// Veri yalnız bu tarayıcıda (localStorage) tutulur; sunucuya hiçbir şey gönderilmez.
// İşaretleme: <div class="ka" data-arac="rpn|8d|5neden|tutanak"></div>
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
  var EN = /^en/i.test(document.documentElement.lang || ''), D = function (t, e) { return EN ? e : t; };   // İngilizcesi olan araçlar: 5neden, 8d
  // ---------- kayıt: aynı araç iki sekmede açıkken ikisinin yazdığı da kalır (31 Aralık 2026) ----------
  // Araç kaydı yalnız açılışta okuyup sonra bütününü yazıyordu; ikinci sekmede eklenen tek satır birincinin bütün tablosunu siliyordu.
  // Şimdi yazmadan önce depo okunur ve üç hâl birleştirilir: baz (son görülen depo), benim, depo. Yalnız burada değişen alan yazılır;
  // satırlar kimlikle (_k) eşlenir. Burada ya da orada silinen satır bazda vardır, geri gelmez.
  function kopya(v) { return v == null ? v : JSON.parse(JSON.stringify(v)); }
  function iz(v) { return JSON.stringify(v == null || v === '' || v === false || (Array.isArray(v) && !v.length) ? '' : v); }
  function yeniKimlik() { return Date.now().toString(36) + Math.random().toString(36).slice(2, 8); }
  // Kimliksiz eski satır kimliğini içeriğinden alır: iki sekme aynı eski kayda aynı kimliği verir.
  function kimlikle(liste) {
    var gorulen = {};
    (liste || []).forEach(function (r) {
      if (!r || typeof r !== 'object' || r._k) return;
      var m = JSON.stringify(r), h = 7; for (var i = 0; i < m.length; i++) h = (h * 31 + m.charCodeAt(i)) >>> 0;
      gorulen[h] = (gorulen[h] || 0) + 1; r._k = 'e' + h.toString(36) + '-' + gorulen[h];
    });
    return liste;
  }
  function satirlari(v) { if (Array.isArray(v)) kimlikle(v); else if (v && Array.isArray(v.aksiyonlar)) kimlikle(v.aksiyonlar); return v; }
  function birlestir(baz, benim, depo) {
    if (iz(benim) === iz(baz)) return depo;
    if (iz(depo) === iz(baz) || iz(depo) === iz(benim)) return benim;
    var d3 = [baz, benim, depo], nesne = function (v) { return v && typeof v === 'object'; };
    if (d3.some(Array.isArray)) {
      d3 = d3.map(function (v) { return Array.isArray(v) ? v : []; });
      if (d3.some(function (l) { return l.some(nesne); })) {
        var ara = d3.map(function (l) { var m = {}; l.forEach(function (r) { m[r._k] = r; }); return m; });
        return d3[2].filter(function (r) { return ara[1][r._k] || !ara[0][r._k]; }).map(function (r) {
          var b = ara[1][r._k]; if (!b) return r;
          var y = birlestir(ara[0][r._k], b, r); Object.keys(b).forEach(function (k) { if (!(k in y)) delete b[k]; }); return Object.assign(b, y);   // ekrandaki satır nesnesi korunur
        }).concat(d3[1].filter(function (r) { return !ara[0][r._k] && !ara[2][r._k]; }));
      }
      var u = []; for (var i = 0; i < Math.max(d3[1].length, d3[2].length); i++) u.push(birlestir(d3[0][i], d3[1][i], d3[2][i]) || '');
      return u;
    }
    if (nesne(benim) && nesne(depo)) {
      var y = {}; Object.keys(depo).concat(Object.keys(benim)).forEach(function (k) { if (!(k in y)) { var v = birlestir((baz || {})[k], benim[k], depo[k]); if (v !== undefined) y[k] = v; } });
      return y;
    }
    return benim;
  }
  // Az önce burada yazılan alanların ÖNCEKİ hâlini, ötekilerin depodaki hâlini verir. İki sekmede aynı anda yazılırken öteki sekme
  // bizim son harfimizi daha görmemiş bir kayıt yazabilir; bu tabanla birleşince eski hâl "öteki değiştirdi" sayılmaz, harf düşmez.
  function tabanla(eski, benim, depo) {
    if (iz(benim) === iz(eski)) return depo;
    var nesne = function (v) { return v && typeof v === 'object'; }, d3 = [eski, benim, depo];
    if (d3.some(Array.isArray)) {
      d3 = d3.map(function (v) { return Array.isArray(v) ? v : []; });
      if (!d3.some(function (l) { return l.some(nesne); })) return Array.from({ length: Math.max(d3[0].length, d3[1].length, d3[2].length) }, function (_, i) { return tabanla(d3[0][i], d3[1][i], d3[2][i]) || ''; });
      var ara = d3.map(function (l) { var m = {}; l.forEach(function (r) { m[r._k] = r; }); return m; });
      // satır eklemek ve silmek hemen kesindir (öteki sekme yeni satırı silerse geri gelmesin); yalnız alanların eski hâli tutulur
      return d3[2].map(function (r) { var e = ara[0][r._k], b = ara[1][r._k]; return !e ? r : b ? tabanla(e, b, r) : e; }).concat(d3[1].filter(function (r) { return !ara[0][r._k] && !ara[2][r._k]; }));
    }
    if (nesne(benim) && nesne(depo)) {
      var y = {}; Object.keys(Object.assign({}, eski, depo, benim)).forEach(function (k) { var v = tabanla((eski || {})[k], benim[k], depo[k]); if (v !== undefined) y[k] = v; });
      return y;
    }
    return eski;
  }
  // al: ekrandaki veri; koy(veri): öteki sekmeden gelenle birleşmiş veriyi ekrana koyar.
  function ortakKayit(anahtar, al, koy) {
    // Okunamayan depo (gizli mod) undefined döner: silinmiş sayılmaz, ekrandaki veri durur.
    function depodan() { var m; try { m = localStorage.getItem(anahtar); } catch (e) { return undefined; } try { return satirlari(JSON.parse(m || 'null')); } catch (e) { return null; } }
    var baz = kopya(depodan()), eski = null, pencere = 0;   // pencere: son yazıştan sonraki 1,5 sn; eski: o sırada kullanılan taban
    window.addEventListener('storage', function (e) {
      if (e.key !== null && e.key !== anahtar) return;
      var d = depodan(), v = satirlari(al()); if (d === undefined) return;
      if (d === null) pencere = clearTimeout(pencere) || 0;   // tarayıcı verisi silindi: eskiler geri yazılmaz
      var y = birlestir(pencere ? eski : baz, kopya(v), kopya(d)); if (pencere) eski = kopya(tabanla(eski, v, d));
      baz = d; koy(y);
    });
    // Pencere kapanınca depoda öteki sekmenin gecikmiş kaydı kaldıysa ekrandaki hâl yazılır.
    function kapat() {
      if (!pencere) return; clearTimeout(pencere); pencere = 0;
      var d = depodan(); if (!d) return;
      var y = birlestir(baz, kopya(satirlari(al())), kopya(d)); if (iz(y) === iz(d)) return;
      try { localStorage.setItem(anahtar, JSON.stringify(y)); baz = y; } catch (e) { saklanmaNotu(false); }
    }
    window.addEventListener('pagehide', kapat);
    return {
      ilk: kopya(baz),
      yaz: function () {
        var v = satirlari(al()), once = iz(v), d = depodan();
        if (d !== undefined) { eski = kopya(tabanla(pencere ? eski : baz, v, d)); clearTimeout(pencere); pencere = setTimeout(kapat, 1500); }
        var y = d === undefined ? v : birlestir(baz, v, kopya(d));
        try { localStorage.setItem(anahtar, JSON.stringify(y)); baz = kopya(y); saklanmaNotu(true); } catch (e) { if (d !== undefined) baz = d; saklanmaNotu(false); /* gizli mod ya da dolu depo */ }
        if (iz(y) !== once) koy(y);
      }
    };
  }
  function degerKoy(girdi, v) { if (girdi.value !== v) girdi.value = v; }   // aynıysa dokunma: imleç yerinde kalsın
  function csvIndir(ad, satirlar) {
    var metin = '﻿' + satirlar.map(function (s) {
      return s.map(function (h) { h = String(h == null ? '' : h); if (/^[=+\-@\t\r]/.test(h)) h = "'" + h; /* Excel formül olarak çalıştırmasın */ return (EN ? /[,"\n]/ : /[;"\n]/).test(h) ? '"' + h.replace(/"/g, '""') + '"' : h; }).join(EN ? ',' : ';');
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
  var SAKLANIR = D('Girdiğin bilgiler yalnız bu tarayıcıda saklanır, hiçbir yere gönderilmez.', 'What you type stays in this browser and is never sent anywhere.');
  var SAKLANAMADI = D('Kaydedilemedi: tarayıcının deposu dolu ya da kapalı. Sayfayı kapatırsan yazdıkların kaybolur; önce Excel\'e indir ya da yazdır.', 'Not saved: this browser\'s storage is full or switched off. What you typed is lost when you close the page; download it for Excel or print it first.');
  function kabuk(kok, baslik, aciklama) {
    kok.replaceChildren();
    kok.appendChild(el('div', { class: 'ka-baslik' }, [el('strong', { text: baslik }), el('span', { text: aciklama })]));
    var govde = el('div', { class: 'ka-govde' }); kok.appendChild(govde);
    kok.appendChild(el('p', { class: 'ka-not ka-saklama', role: 'status', text: SAKLANIR }));
    return govde;
  }
  // Yazılamayan kayıt için "bu tarayıcıda saklanır" denmez: yenileyince her şey gider, kullanıcı önce indirebilsin.
  function saklanmaNotu(oldu) {
    [].forEach.call(document.querySelectorAll('.ka-saklama'), function (p) {
      var m = oldu ? SAKLANIR : SAKLANAMADI;
      if (p.textContent !== m) { p.textContent = m; p.classList.toggle('ka-saklanamadi', !oldu); }
    });
  }
  // Örnek, doldurulmuş formun üzerine sormadan yazılmaz (temizle düğmeleriyle aynı onay).
  function ornekOnayi(dolu) { return !dolu || window.confirm(D('Yazdıkların silinip yerine örnek gelsin mi?', 'Replace what you typed with the example?')); }
  function kunye() { return el('p', { class: 'ka-kunye', text: D('İş / istasyon: ____________________   Hazırlayan: ____________________   Tarih: ' + trTarih(gunEkle(0)), 'Job / station: ____________________   Prepared by: ____________________   Date: ____________________') }); }
  function tablo(basliklar, satirlar, sinif) {
    return el('table', sinif ? { class: sinif } : null, [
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
    { adim: 'Ürünü al', hata: 'Yanlış ürün', etki: 'Müşteriye yanlış ürün, iade', s: 7, neden: 'Benzer ambalajlar yan yana', o: 6, kontrol: 'Paketlemede gözle kontrol', d: 6, onlem: 'El terminalinde barkod okutma zorunlu; benzer ürünler ayrı göze', sorumlu: 'Süreç sorumlusu', gun: 14, ys: 7, yo: 4, yd: 1 },
    { adim: 'Ürünü al', hata: 'Eksik adet', etki: 'Eksik teslimat, şikâyet', s: 6, neden: 'Koli içi adet etikette yok', o: 5, kontrol: 'Paketlemede rastgele sayım', d: 7, onlem: 'Gözde adet etiketi; paketlemede tartım kontrolü', sorumlu: 'Vardiya amiri', gun: 7, ys: 6, yo: 3, yd: 4 },
    { adim: 'Araca koy', hata: 'Hasarlı ürün', etki: 'İade, ürün kaybı', s: 5, neden: 'Ağır ürün hafifin üstünde', o: 4, kontrol: 'Paketlemede gözle kontrol', d: 6 },
    { adim: 'Paketlemeye bırak', hata: 'Yanlış masaya bırakma', etki: 'Gecikme', s: 3, neden: 'Masa numarası görünmüyor', o: 3, kontrol: 'Paketlemeci her kolide masa numarasına bakıyor', d: 5 }
  ];
  // Eşikler bu aracın kabulüdür, standart değildir; ekranda ve rehberde yazar.
  var ESIK = { yuksek: 200, orta: 100 };
  var ESIK_NOT = 'Bu aracın sınırları: RPN ' + ESIK.yuksek + ' ve üstü yüksek, ' + ESIK.orta + '–' + (ESIK.yuksek - 1) + ' orta, altı düşük; şiddet 9–10 her zaman yüksek. Evrensel bir eşik yoktur, kurumunun eşiği varsa onu kullan.';
  function oncelik(s, rpn) {
    if (s >= 9) return { sinif: 'yuksek', metin: 'Yüksek öncelik: şiddet 9–10. RPN ne olursa olsun önlem alın.' };
    if (rpn >= ESIK.yuksek) return { sinif: 'yuksek', metin: 'Yüksek öncelik: önlem, sorumlu ve tarih belirleyin.' };
    if (rpn >= ESIK.orta) return { sinif: 'orta', metin: 'Orta öncelik: önlem planlayın, bir sonraki gözden geçirmede bakın.' };
    return { sinif: 'dusuk', metin: 'Düşük öncelik: mevcut kontrolle izleyin.' };
  }
  function rpnAraci(kok) {
    var ANAHTAR = 'ka-rpn-v1';
    var kayit = ortakKayit(ANAHTAR, function () { return satirlar; }, function (v) { satirlar = v || []; ciz(); }), satirlar = kayit.ilk || [];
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
    govde.appendChild(el('p', { class: 'ka-ipucu', text: ESIK_NOT }));
    var tabloKap = el('div', { class: 'table-wrap ka-tablo', role: 'region', 'aria-label': 'FMEA satırları', tabindex: '0' });
    govde.appendChild(el('div', { class: 'ka-dugmeler' }, [
      dugme('Satırı tabloya ekle', ekle, true), dugme('Örneği yükle', function () {
        if (!ornekOnayi(satirlar.length)) return;
        satirlar = RPN_ORNEK.map(function (r) { var k = Object.assign({}, r); if (k.gun) k.termin = isGunuEkle(k.gun); delete k.gun; return k; }); kaydet();
      }),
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
      satirlar.push({ _k: yeniKimlik(), adim: g.adim.value.trim(), hata: g.hata.value.trim(), etki: g.etki.value.trim(), s: +g.s.value, neden: g.neden.value.trim(), o: +g.o.value, kontrol: g.kontrol.value.trim(), d: +g.d.value });
      ['adim', 'hata', 'etki', 'neden', 'kontrol'].forEach(function (k) { g[k].value = ''; });
      kaydet(); g.adim.focus();
    }
    function sirali() { return satirlar.map(function (r, i) { return { r: r, i: i, rpn: r.s * r.o * r.d }; }).sort(function (a, b) { return b.rpn - a.rpn || b.r.s - a.r.s; }); }
    function kaydet() { kayit.yaz(); ciz(); }
    function yeniRpn(r) { return r.ys && r.yo && r.yd ? r.ys * r.yo * r.yd : ''; }
    function yeniPuan(r) { return r.ys || r.yo || r.yd ? [r.ys, r.yo, r.yd].map(function (p) { return p || '–'; }).join(' · ') : ''; }
    // Her satırın altında: önlem, sorumlu, termin ve önlem sonrası puanlar. Yazarken tablo yeniden çizilmez (odak kaybolmasın).
    function onlemSatiri(r) {
      var ozetEl = el('summary');
      function basla() { var n = yeniRpn(r); ozetEl.textContent = r.onlem ? 'Önlem: ' + r.onlem + ' · ' + (r.sorumlu || 'sorumlu yok') + ' · ' + (trTarih(r.termin) || 'termin yok') + (n ? ' · yeni RPN ' + n : '') : 'Önlem, sorumlu, termin ve yeni puan ekle'; }
      function girdi(ad, tur, uz) { var i = el('input', { type: tur, name: ad, maxlength: String(uz || 160) }); i.value = r[ad] || ''; i.addEventListener('input', function () { r[ad] = i.value; kayit.yaz(); basla(); }); return i; }
      function puan(ad, kaynak) {
        var s = el('select', { name: ad }, [el('option', { value: '', text: 'Henüz yok' })].concat(OLCEK[kaynak].map(function (t, i) { return el('option', { value: String(i + 1), text: t }); })));
        s.value = r[ad] ? String(r[ad]) : ''; s.addEventListener('change', function () { r[ad] = +s.value || ''; kayit.yaz(); basla(); }); return s;
      }
      basla();
      return el('tr', { class: 'ka-onlem', 'data-k': r._k || '' }, [el('td', { colspan: '6' }, [el('details', null, [ozetEl, el('div', { class: 'ka-izgara' }, [
        alan('Önlem', girdi('onlem', 'text', 200)), alan('Sorumlu', girdi('sorumlu', 'text', 60)), alan('Termin', girdi('termin', 'date')),
        alan('Yeni şiddet (Ş)', puan('ys', 's')), alan('Yeni olasılık (O)', puan('yo', 'o')), alan('Yeni saptanabilirlik (S)', puan('yd', 'd'), 'Yeni puanları önlem uygulanıp etkisi görülünce gir.')
      ])])])]);
    }
    // Öteki sekme yazınca tablo yeniden çizilir: açık önlem satırı ve yazılan alan yerinde kalır.
    function ciz() {
      var acik = [].map.call(tabloKap.querySelectorAll('details[open]'), function (e) { return e.closest('tr').getAttribute('data-k'); });
      var o = tabloKap.contains(document.activeElement) && document.activeElement.closest('.ka-onlem') ? document.activeElement : null, ok = o && [o.closest('tr').getAttribute('data-k'), o.name];
      tabloyuCiz();
      [].forEach.call(tabloKap.querySelectorAll('.ka-onlem'), function (tr) {
        var k = tr.getAttribute('data-k'); if (acik.indexOf(k) >= 0) tr.querySelector('details').open = true;
        if (ok && ok[0] === k && ok[1]) tr.querySelector('[name="' + ok[1] + '"]').focus();
      });
    }
    function tabloyuCiz() {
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
        tb.appendChild(onlemSatiri(x.r));
      });
      tabloKap.replaceChildren(el('table', null, [el('thead', null, [el('tr', null, ['Hata türü', 'Etki (Ş)', 'Neden (O)', 'Mevcut kontrol (S)', 'RPN', ''].map(function (b) { return el('th', { text: b }); }))]), tb]));
    }
    function csvSatirlari() {
      return [['Süreç adımı', 'Hata türü', 'Etki', 'Ş', 'Neden', 'O', 'Mevcut kontrol', 'S', 'RPN', 'Öncelik', 'Önlem', 'Sorumlu', 'Termin', 'Yeni Ş', 'Yeni O', 'Yeni S', 'Yeni RPN']].concat(sirali().map(function (x) {
        return [x.r.adim, x.r.hata, x.r.etki, x.r.s, x.r.neden, x.r.o, x.r.kontrol, x.r.d, x.rpn, oncelik(x.r.s, x.rpn).metin, x.r.onlem, x.r.sorumlu, trTarih(x.r.termin), x.r.ys, x.r.yo, x.r.yd, yeniRpn(x.r)];
      }));
    }
    function ozet() {
      var c = csvSatirlari();
      return el('div', null, [el('h2', { text: 'FMEA tablosu' }), kunye(), tablo(c[0].slice(0, 10), c.slice(1).map(function (r) { return r.slice(0, 10); })), el('p', { text: ESIK_NOT }),
        el('h3', { text: 'Önlemler ve önlem sonrası puanlar' }),
        tablo(['Hata türü', 'Önlem', 'Sorumlu', 'Termin', 'Yeni Ş · O · S', 'Yeni RPN'], sirali().map(function (x) { return [x.r.hata, x.r.onlem || '', x.r.sorumlu || '', trTarih(x.r.termin), yeniPuan(x.r), yeniRpn(x.r)]; }), 'ka-onlemler')]);
    }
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
  var ADIMLAR_EN = [
    ['D0', 'Prepare and contain the emergency', 'Does this need an 8D? If there is an immediate danger, the first action.', 'Complaint count and product group are known, the cause is not: an 8D is opened.'],
    ['D1', 'Team', '4 to 6 people including someone who does the job, plus an owner.', 'Packing shift supervisor, two packers, one person from customer service, the carrier\'s site contact; owner: warehouse manager.'],
    ['D2', 'Problem description', 'What, where, when, how much? Where is it NOT seen?', 'Damaged-delivery complaints on glass and ceramics: 11 a week since 1 October (3 before). 80% from orders packed on shift B; no rise in textiles or books.'],
    ['D3', 'Interim containment', 'The quick action that protects the customer until the root cause is found, and its effect.', 'Glass and ceramics packed at a separate bench in a double box with extra filling; shake check before dispatch. Complaints the following week: 4.'],
    ['D4', 'Root cause', 'Why did it occur? Why was it not detected? Verified with data.', 'Occurrence: shift B switched to a new box supplier; drop test broke 6 of 10 (old box: 1). Escape: the packing instruction names no box type, and packaging is not checked at goods-in.'],
    ['D5', 'Choose the permanent fix', 'A fix for each root cause; was it tried on a small scale?', 'Old box specification for fragile products; box type by product group written into the instruction; packaging specification check at goods-in.'],
    ['D6', 'Implement and verify', 'The result on the same measure as D2. When was containment removed?', 'Four weeks at an average of 2 complaints a week. Double boxing removed, watched for one more week, no rise.'],
    ['D7', 'Prevent recurrence', 'Instruction, specification, training and FMEA updates; other areas.', 'Box check at the other two warehouses; packaging changes now need quality approval; an "unsuitable box" row added to the packing FMEA.'],
    ['D8', 'Close and recognise the team', 'Who was the result shared with, and where is the report?', 'Result shared with the team and the manager, team named at the monthly meeting, report filed in the quality folder.']
  ];
  if (EN) ADIMLAR = ADIMLAR_EN;
  function sekizDAraci(kok) {
    var ANAHTAR = D('ka-8d-v1', 'ka-8d-en-v1');   // iki dilin taslağı karışmasın
    var kayit = ortakKayit(ANAHTAR, function () { var v = { baslik: baslik.value }; ADIMLAR.forEach(function (a) { v[a[0]] = kutular[a[0]].value; }); return v; },
      function (v) { v = v || {}; degerKoy(baslik, v.baslik || ''); ADIMLAR.forEach(function (a) { degerKoy(kutular[a[0]], v[a[0]] || ''); }); ciz(); }), veri = kayit.ilk || {};
    var govde = kabuk(kok, D('8D formu', '8D worksheet'), D('Kendi sorununla adımları doldur; eksik ya da riskli adımları form uyarır.', 'Fill in the steps for your own problem; the worksheet flags steps that are missing or risky.'));
    var baslik = el('input', { type: 'text', maxlength: '120', placeholder: D('ör. Cam ve seramikte hasarlı koli şikâyeti', 'e.g. Damaged-parcel complaints on glass and ceramics') });
    baslik.value = veri.baslik || '';
    govde.appendChild(alan(D('8D konusu', '8D subject'), baslik));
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
      dugme(D('Örneği doldur', 'Fill in the example'), function () { if (!ornekOnayi(baslik.value.trim() || ADIMLAR.some(function (a) { return dolu(a[0]); }))) return; baslik.value = D('Cam ve seramikte hasarlı koli şikâyeti', 'Damaged-parcel complaints on glass and ceramics'); ADIMLAR.forEach(function (a) { kutular[a[0]].value = a[3]; }); kaydet(); }),
      dugme(D('Excel\'e indir (CSV)', 'Download for Excel (CSV)'), function () { csvIndir('8d.csv', csvSatirlari()); }, true), dugme(D('Yazdır', 'Print'), function () { yazdir(kok, ozet()); }),
      dugme(D('Formu temizle', 'Clear the worksheet'), function () { if (window.confirm(D('Form temizlensin mi?', 'Clear the worksheet?'))) { baslik.value = ''; ADIMLAR.forEach(function (a) { kutular[a[0]].value = ''; }); kaydet(); } })
    ]));
    function dolu(k) { return kutular[k].value.trim().length > 0; }
    function uyarilar() {
      var u = [];
      if ((dolu('D4') || dolu('D5')) && !dolu('D3')) u.push(D('D3 boş: kök neden aranırken müşteri neyle korunuyor?', 'D3 is empty: what protects the customer while the root cause is being found?'));
      if (dolu('D4') && !(EN ? /escape|detect|caught|check|inspect|notic/i : /yakalan|kontrol|fark ed/i).test(kutular.D4.value)) u.push(D('D4\'te "neden yakalanmadı?" sorusu cevapsız görünüyor.', 'D4 does not seem to answer "why was it not detected?"'));
      if (dolu('D4') && (EN ? /human error|operator error|careless|negligen/i : /insan hatası|dikkatsiz|ihmal/i).test(kutular.D4.value)) u.push(D('D4 "insan hatası"nda kalmış: sistem bu hataya neden izin verdi?', 'D4 stops at "human error": why did the system allow that error?'));
      if ((dolu('D7') || dolu('D8')) && !dolu('D6')) u.push(D('D6 boş: etkisi ölçülmeden 8D kapanmaz.', 'D6 is empty: an 8D does not close until the effect has been measured.'));
      if (dolu('D6') && !/\d/.test(kutular.D6.value)) u.push(D('D6\'da sayı yok: D2\'deki ölçüyle karşılaştırın.', 'D6 has no number: compare against the measure in D2.'));
      return u;
    }
    function kaydet() { kayit.yaz(); ciz(); }
    function ciz() {
      var n = ADIMLAR.filter(function (a) { return dolu(a[0]); }).length, u = uyarilar();
      durum.replaceChildren(el('span', { class: 'ka-rpn', text: n + D(' / 9 adım dolu', ' / 9 steps filled in') }));
      if (u.length) u.forEach(function (m) { durum.appendChild(el('span', { class: 'ka-rozet orta', text: m })); });
      else if (n === 9) durum.appendChild(el('span', { class: 'ka-rozet dusuk', text: D('Bütün adımlar dolu.', 'All steps are filled in.') }));
    }
    function csvSatirlari() { return [D(['Adım', 'Başlık', 'İçerik'], ['Step', 'Heading', 'Content']), ['', D('8D konusu', '8D subject'), baslik.value]].concat(ADIMLAR.map(function (a) { return [a[0], a[1], kutular[a[0]].value]; })); }
    function ozet() {
      var d = el('div', null, [el('h2', { text: D('8D raporu: ', '8D report: ') + (baslik.value || D('konu girilmedi', 'no subject entered')) }), kunye()]);
      ADIMLAR.forEach(function (a) { d.appendChild(el('h3', { text: a[0] + ' · ' + a[1] })); d.appendChild(el('p', { text: kutular[a[0]].value || '–' })); });
      return d;
    }
    ciz();
  }

  // ---------- 3. Balık kılçığı + 5 Neden ----------
  var DALLAR = [['insan', D('İnsan', 'People')], ['makine', D('Makine', 'Machine')], ['yontem', D('Yöntem', 'Method')], ['malzeme', D('Malzeme', 'Material')], ['olcum', D('Ölçüm', 'Measurement')], ['cevre', D('Çevre', 'Environment')]];
  // Zincir: Ohno (1988), Toyota Production System, s. 17. Dallardaki diğer olası nedenler örnek için eklendi.
  var BK_ORNEK = !EN ? {
    problem: 'Makine durdu',
    insan: 'Yağ kontrolü atlanmış', makine: 'Yatak yağsız\nPompa mili aşınmış', yontem: 'Bakım planında pompa yok',
    malzeme: 'Yağa metal talaşı karışmış', olcum: 'Yağ basıncı izlenmiyor', cevre: 'Talaşlı ortam',
    zincir: ['Aşırı yük oluştu, sigorta attı', 'Yatak yeterince yağlanmıyor', 'Yağ pompası yeterince basmıyor', 'Pompa mili aşınmış, boşluk yapıyor', 'Süzgeç takılı değil, metal talaşı giriyor'],
    dogrulandi: true, kanit: 'Pompa söküldü: mil aşınmış, içinde metal talaşı var',
    onlem: 'Pompaya süzgeç tak (hemen); aynı tip makinelerde süzgeci kontrol et (kalıcı)'
  } : {
    problem: 'The machine stopped',
    insan: 'Oil check skipped', makine: 'Bearing running dry\nPump shaft worn', yontem: 'Pump missing from the service plan',
    malzeme: 'Metal scrap in the oil', olcum: 'Oil pressure not monitored', cevre: 'Scrap around the machine',
    zincir: ['An overload blew the fuse', 'The bearing was short of lubrication', 'The oil pump was not drawing enough', 'The pump shaft was worn and loose', 'There was no strainer, so metal scrap got in'],
    dogrulandi: true, kanit: 'Pump opened: worn shaft, metal scrap inside',
    onlem: 'Fit a strainer to the pump (now); check the strainer on every similar machine (permanent)'
  };
  function besNedenAraci(kok) {
    var ANAHTAR = 'ka-5neden-v1' + D('', '-en'), BK = D('Balık kılçığı', 'Fishbone');
    var kayit = ortakKayit(ANAHTAR, function () { return veri; }, function (v) { veri = v || { zincir: [] }; doldur(true); }), veri = kayit.ilk || { zincir: [] };
    var govde = kabuk(kok, D('Balık kılçığı ve 5 Neden', 'Fishbone and 5 Whys'), D('Olası nedenleri altı dala yaz, en güçlü olandan "neden?" diye sorarak kök nedene in.', 'Write possible causes on six branches, then ask why from the strongest one down to the root cause.'));
    var g = {};
    g.problem = el('input', { type: 'text', maxlength: '140', placeholder: D('ör. 3 numaralı makine bu ay 4 kez durdu', 'e.g. Machine 3 stopped 4 times this month') });
    govde.appendChild(alan(D('Problem (ölçülebilir, kişiden bağımsız)', 'Problem (measurable, no names)'), g.problem));
    var dallar = el('div', { class: 'ka-izgara ka-dallar' });
    DALLAR.forEach(function (d) {
      g[d[0]] = el('textarea', { rows: '2', maxlength: '600', placeholder: D('Her satıra bir olası neden', 'One possible cause per line') });
      dallar.appendChild(alan(d[1], g[d[0]]));
    });
    govde.appendChild(dallar);
    var sema = el('div', { class: 'ka-balik', role: 'img' });
    govde.appendChild(sema);
    govde.appendChild(el('h4', { class: 'ka-ara', text: D('5 Neden zinciri', '5 Whys chain') }));
    var zincirKap = el('ol', { class: 'ka-zincir' });
    govde.appendChild(zincirKap);
    g.dogrulandi = el('input', { type: 'checkbox' });
    g.kanit = el('input', { type: 'text', maxlength: '200', placeholder: D('ör. 4 duruşun 3’ünde pompa yağ basmıyordu', 'e.g. the pump was dry in 3 of 4 stops') });
    g.onlem = el('input', { type: 'text', maxlength: '200', placeholder: D('Kök nedeni ortadan kaldıran önlem', 'What removes the root cause') });
    govde.appendChild(el('label', { class: 'ka-onay' }, [g.dogrulandi, D(' Seçilen neden veriyle doğrulandı', ' The chosen cause is verified with data')]));
    govde.appendChild(el('div', { class: 'ka-izgara' }, [alan(D('Kanıt (hangi veri?)', 'Evidence (which data?)'), g.kanit), alan(D('Önlem', 'Countermeasure'), g.onlem)]));
    var durum = el('div', { class: 'ka-sonuc', 'aria-live': 'polite' });
    govde.appendChild(durum);
    govde.appendChild(el('div', { class: 'ka-dugmeler' }, [
      dugme(D('Örneği yükle', 'Load the example'), function () {
        if (!ornekOnayi(veri.dogrulandi || Object.keys(g).some(function (k) { return k !== 'dogrulandi' && g[k].value.trim(); }) || veri.zincir.some(function (z) { return z && z.trim(); }))) return;
        veri = JSON.parse(JSON.stringify(BK_ORNEK)); doldur(); kaydet(); }),
      dugme(D('Excel\'e indir (CSV)', 'Download for Excel (CSV)'), function () { csvIndir(D('kok-neden.csv', 'root-cause.csv'), csvSatirlari()); }, true), dugme(D('Yazdır', 'Print'), function () { yazdir(kok, ozet()); }),
      dugme(D('Temizle', 'Clear'), function () { if (window.confirm(D('Çalışma temizlensin mi?', 'Clear this worksheet?'))) { veri = { zincir: [] }; doldur(); kaydet(); } })
    ]));
    var ekleDugme = dugme(D('+ Bir neden daha sor', '+ Ask why once more'), function () { if (sorular.length < 7) { yeniSoru(''); etiketle(); sorular[sorular.length - 1].inp.focus(); } });
    zincirKap.after(ekleDugme);
    var sorular = [];
    function yeniSoru(v) {
      var i = sorular.length, inp = el('input', { type: 'text', maxlength: '200', placeholder: D('Cevap', 'Answer') }), soru = el('span', { class: 'ka-soru' });
      inp.value = v || '';
      inp.addEventListener('input', function () { veri.zincir[i] = inp.value; kaydet(); etiketle(); });
      sorular.push({ inp: inp, soru: soru });
      zincirKap.appendChild(el('li', null, [soru, inp]));
      ekleDugme.hidden = sorular.length >= 7;
    }
    function etiketle() {
      sorular.forEach(function (q, i) { var once = i === 0 ? (g.problem.value.trim() || 'Problem') : (sorular[i - 1].inp.value.trim() || '…'); q.soru.textContent = D('Neden: ' + once + '?', 'Why: ' + once + '?'); });
    }
    function zincirCiz(yerinde) {   // yerinde: öteki sekmeden geldi, yazılan kutu yeniden kurulmaz
      var n = Math.max(5, veri.zincir.length, yerinde ? sorular.length : 0);
      if (yerinde && n === sorular.length) { sorular.forEach(function (q, i) { degerKoy(q.inp, veri.zincir[i] || ''); }); etiketle(); return; }
      zincirKap.replaceChildren(); sorular = [];
      for (var i = 0; i < n; i++) yeniSoru(veri.zincir[i]);
      etiketle();
    }
    function liste(ad) { return (veri[ad] || '').split('\n').map(function (s) { return s.trim(); }).filter(Boolean); }
    function semaCiz() {
      sema.replaceChildren();
      sema.setAttribute('aria-label', D('Balık kılçığı: ' + (veri.problem || 'problem girilmedi'), 'Fishbone: ' + (veri.problem || 'no problem entered')));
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
      durum.replaceChildren(el('span', { class: 'ka-rpn', text: k ? D('Kök neden adayı: ' + k, 'Root cause candidate: ' + k) : D('Zinciri doldurdukça son cevap kök neden adayı olur.', 'As you fill in the chain, the last answer becomes the root cause candidate.') }));
      if (k && /insan hatası|dikkatsiz|ihmal|unuttu|human error|careless|negligen|forgot/i.test(k)) durum.appendChild(el('span', { class: 'ka-rozet orta', text: D('İnsan hatasında durma: sistem bu hataya neden izin verdi?', 'Do not stop at human error: why did the system allow it?') }));
      if (k && /hava|yağmur|şans|tesadüf|\b(weather|rain|bad luck|chance)\b/i.test(k)) durum.appendChild(el('span', { class: 'ka-rozet orta', text: D('Kontrol dışı bir nedende durma: bir neden daha sor.', 'Do not stop at something outside your control: ask why once more.') }));
      if (k && n < 3) durum.appendChild(el('span', { class: 'ka-rozet orta', text: D('Zincir kısa: belirtiyi değil nedeni bulduğundan emin ol.', 'Short chain: make sure this is a cause and not a symptom.') }));
      if (k && !veri.dogrulandi) durum.appendChild(el('span', { class: 'ka-rozet orta', text: D('Henüz doğrulanmadı: veriyle desteklenmeden kök neden sayılmaz.', 'Not verified yet: without data it is not a root cause.') }));
      if (k && veri.dogrulandi && !veri.onlem) durum.appendChild(el('span', { class: 'ka-rozet orta', text: D('Önlem boş: kök nedeni ortadan kaldıracak önlemi yaz.', 'No countermeasure yet: write what will remove the root cause.') }));
      if (k && veri.dogrulandi && veri.onlem && n >= 3) durum.appendChild(el('span', { class: 'ka-rozet dusuk', text: D('Doğrulanmış kök neden ve önlem hazır. Önlemden sonra aynı ölçüye tekrar bak.', 'Verified root cause and countermeasure ready. Check the same measure again afterwards.') }));
    }
    function doldur(yerinde) {
      ['problem', 'kanit', 'onlem'].concat(DALLAR.map(function (d) { return d[0]; })).forEach(function (k) { degerKoy(g[k], veri[k] || ''); });
      g.dogrulandi.checked = !!veri.dogrulandi; veri.zincir = veri.zincir || [];
      zincirCiz(yerinde === true); semaCiz(); durumCiz();
    }
    function kaydet() {
      ['problem', 'kanit', 'onlem'].concat(DALLAR.map(function (d) { return d[0]; })).forEach(function (k) { veri[k] = g[k].value; });
      veri.dogrulandi = g.dogrulandi.checked;
      while (veri.zincir.length && !veri.zincir[veri.zincir.length - 1]) veri.zincir.pop();
      kayit.yaz(); semaCiz(); durumCiz();
    }
    Object.keys(g).forEach(function (k) { g[k].addEventListener(k === 'dogrulandi' ? 'change' : 'input', kaydet); });
    g.problem.addEventListener('input', function () { etiketle(); });
    function csvSatirlari() {
      var r = [D(['Bölüm', 'Madde', 'İçerik'], ['Section', 'Item', 'Content']), ['Problem', '', veri.problem || '']];
      DALLAR.forEach(function (d) { liste(d[0]).forEach(function (s) { r.push([BK, d[1], s]); }); });
      veri.zincir.forEach(function (s, i) { if (s) r.push([D('5 Neden', '5 Whys'), D(String(i + 1) + '. neden', 'Why ' + (i + 1)), s]); });
      var SN = D('Sonuç', 'Result'); r.push([SN, D('Kök neden', 'Root cause'), kokNeden()], [SN, D('Veriyle doğrulandı', 'Verified with data'), veri.dogrulandi ? D('Evet', 'Yes') : D('Hayır', 'No')], [SN, D('Kanıt', 'Evidence'), veri.kanit || ''], [SN, D('Önlem', 'Countermeasure'), veri.onlem || '']);
      return r;
    }
    function ozet() {
      var d = el('div', null, [el('h2', { text: D('Kök neden analizi: ' + (veri.problem || 'problem girilmedi'), 'Root cause analysis: ' + (veri.problem || 'no problem entered')) }), kunye()]);
      var kopya = sema.cloneNode(true); d.appendChild(kopya);
      var c = csvSatirlari(); d.appendChild(tablo(c[0], c.slice(1).filter(function (s) { return s[0] !== BK; })));
      return d;
    }
    doldur();
  }

  // ---------- 4. Toplantı tutanağı ve aksiyon listesi ----------
  var TT_ORNEK = {
    ad: 'Haftalık depo operasyon toplantısı', tarih: '', saat: '09:00–09:30', yer: 'Sevkiyat ofisi',
    yoneten: 'Deniz Yılmaz (depo müdürü)', yazan: 'Ece Kaya',
    katilan: 'Deniz Yılmaz, Ece Kaya, Mert Aras (A vardiya), Selin Aydın (B vardiya), Can Öz (stok kontrol)',
    katilmayan: 'Burak Şen (izinli)',
    gundem: 'Geçen haftanın aksiyonları: 4 aksiyonun 3\'ü kapandı, rampa kapısı tamiri gecikti\nB vardiyasında sevkiyat kesim saati kaçıyor: son hafta 3 gün geç yükleme\nSayım farkları: C koridorunda 12 lokasyonda fark\nKarar: B vardiyasında 16:00\'dan sonra gelen siparişler ertesi güne planlanacak\nKarar: C koridoru sayımı cuma kapanıştan önce yapılacak',
    aksiyonlar: [
      { is: 'Rampa 3 kapısının tamiri için servis tarihini kesinleştir', sorumlu: 'Mert Aras', termin: '', durum: 'Açık' },
      { is: 'B vardiyası geç yükleme nedenlerini (3 gün) siparişe göre listele', sorumlu: 'Selin Aydın', termin: '', durum: 'Açık' },
      { is: 'C koridorunda 12 farklı lokasyonu yeniden say ve sonucu raporla', sorumlu: 'Can Öz', termin: '', durum: 'Açık' },
      { is: '16:00 sonrası sipariş kuralını müşteri hizmetlerine yazılı bildir', sorumlu: 'Deniz Yılmaz', termin: '', durum: 'Açık' }
    ]
  };
  function yerelIso(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function gunEkle(n) { var d = new Date(); d.setDate(d.getDate() + n); return yerelIso(d); }
  // Örnek tarihler hafta sonuna düşmesin: n iş günü sonrası ve bugünden sonraki ilk cuma.
  function isGunuEkle(n) { var d = new Date(); while (n > 0) { d.setDate(d.getDate() + 1); if (d.getDay() % 6) n--; } return yerelIso(d); }
  function gelecekCuma() { return gunEkle(((5 - new Date().getDay() + 7) % 7) || 7); }
  function trTarih(iso) { if (!iso) return ''; var p = iso.split('-'); return p.length === 3 ? p[2] + '.' + p[1] + '.' + p[0] : iso; }
  function tutanakAraci(kok) {
    var ANAHTAR = 'ka-tutanak-v1';
    var kayit = ortakKayit(ANAHTAR, function () { return veri; }, function (v) { veri = v || {}; veri.aksiyonlar = veri.aksiyonlar || []; doldur(); }), veri = kayit.ilk || { aksiyonlar: [] };
    veri.aksiyonlar = veri.aksiyonlar || [];
    var govde = kabuk(kok, 'Toplantı tutanağı', 'Bilgileri doldur, kararları ve aksiyonları yaz; tutanağı yazdır ya da e-posta metni olarak kopyala.');
    var g = {};
    function metin(ad, ph, uz) { var i = el('input', { type: ad === 'tarih' ? 'date' : 'text', maxlength: String(uz || 120), placeholder: ph || '' }); g[ad] = i; return i; }
    govde.appendChild(el('div', { class: 'ka-izgara' }, [
      alan('Toplantı adı', metin('ad', 'ör. Haftalık depo operasyon toplantısı')),
      alan('Tarih', metin('tarih')),
      alan('Saat', metin('saat', 'ör. 09:00–09:30', 30)),
      alan('Yer / bağlantı', metin('yer', 'ör. Sevkiyat ofisi', 80)),
      alan('Yöneten', metin('yoneten', 'Toplantıyı yöneten kişi', 80)),
      alan('Tutanağı yazan', metin('yazan', 'Not tutan kişi', 80))
    ]));
    g.katilan = el('textarea', { rows: '2', maxlength: '600', placeholder: 'Adları virgülle ayır' });
    g.katilmayan = el('textarea', { rows: '1', maxlength: '300', placeholder: 'Davetli olup gelmeyenler (isteğe bağlı)' });
    govde.appendChild(el('div', { class: 'ka-izgara' }, [alan('Katılanlar', g.katilan), alan('Katılmayanlar', g.katilmayan)]));
    g.gundem = el('textarea', { rows: '5', maxlength: '3000', placeholder: 'Her satıra bir gündem maddesi ya da karar. Kararları "Karar:" ile başlat.' });
    govde.appendChild(alan('Görüşülenler ve kararlar', g.gundem, 'Konuşmayı değil sonucu yaz: ne karar verildi, hangi sayı konuşuldu?'));

    govde.appendChild(el('h4', { class: 'ka-ara', text: 'Aksiyonlar' }));
    var a = {};
    a.is = el('input', { type: 'text', maxlength: '200', placeholder: 'Ne yapılacak? Fiille yaz: "… listele", "… gönder"' });
    a.sorumlu = el('input', { type: 'text', maxlength: '60', placeholder: 'Tek kişi' });
    a.termin = el('input', { type: 'date' });
    govde.appendChild(el('div', { class: 'ka-izgara ka-aksiyon-gir' }, [alan('İş', a.is), alan('Sorumlu', a.sorumlu), alan('Termin', a.termin)]));
    var uyari = el('div', { class: 'ka-sonuc', 'aria-live': 'polite' });
    govde.appendChild(uyari);
    var tabloKap = el('div', { class: 'table-wrap ka-tablo', role: 'region', 'aria-label': 'Aksiyon listesi', tabindex: '0' });
    govde.appendChild(el('div', { class: 'ka-dugmeler' }, [dugme('Aksiyonu ekle', ekle, true)]));
    govde.appendChild(tabloKap);
    var durum = el('div', { class: 'ka-sonuc', 'aria-live': 'polite' });
    govde.appendChild(durum);
    govde.appendChild(el('div', { class: 'ka-dugmeler' }, [
      dugme('Örneği yükle', function () {
        if (!ornekOnayi(veri.aksiyonlar.length || ALANLAR.some(function (k) { return g[k].value.trim(); }))) return;
        veri = JSON.parse(JSON.stringify(TT_ORNEK)); veri.tarih = gunEkle(0);
        // Sayım aksiyonu "cuma kapanıştan önce" kararını uygular: termini de cumadır.
        veri.aksiyonlar.forEach(function (x, i) { x.termin = [isGunuEkle(2), isGunuEkle(3), gelecekCuma(), isGunuEkle(1)][i]; });
        doldur(); kaydet();
      }),
      dugme('Yazdır / PDF', function () { yazdir(kok, ozet()); }, true),
      dugme('E-posta metnini kopyala', kopyala),
      dugme('Aksiyonları Excel\'e indir (CSV)', function () { csvIndir('aksiyonlar.csv', csvSatirlari()); }),
      dugme('Boş şablonu yazdır', function () { yazdir(kok, bosSablon()); }),
      dugme('Temizle', function () { if (window.confirm('Tutanak temizlensin mi?')) { veri = { aksiyonlar: [] }; doldur(); kaydet(); } })
    ]));
    var ALANLAR = ['ad', 'tarih', 'saat', 'yer', 'yoneten', 'yazan', 'katilan', 'katilmayan', 'gundem'];

    function sorumluSorunu(s) {
      s = s.trim();
      if (!s) return 'Sorumlu boş: her aksiyonun tek bir sahibi olmalı.';
      if (/,|\/|&|\bve\b|\bile\b|ekip|herkes|tüm|hep birlikte|departman|birim/i.test(s)) return '"' + s + '" birden çok kişi gibi duruyor: işi takip edecek tek kişiyi yaz, diğerleri destek olur.';
      return '';
    }
    function isSorunu(t) {
      t = t.trim();
      if (!t) return 'İş boş.';
      if (t.split(/\s+/).length < 3) return '"' + t + '" çok kısa: bir hafta sonra okuyan ne yapılacağını anlar mı?';
      if (/^(takip|kontrol|görüşül|değerlendiril|bakıl|incelen)/i.test(t) && t.split(/\s+/).length < 5) return '"' + t + '" belirsiz: neyin, hangi sonuçla yapılacağını yaz.';
      return '';
    }
    function bugun() { return yerelIso(new Date()); }
    function ekle() {
      var x = { _k: yeniKimlik(), is: a.is.value.trim(), sorumlu: a.sorumlu.value.trim(), termin: a.termin.value, durum: 'Açık' };
      var sorun = [isSorunu(x.is), sorumluSorunu(x.sorumlu), x.termin ? '' : 'Termin boş: "en kısa sürede" bir tarih değildir.'].filter(Boolean);
      if (!x.is) { uyari.replaceChildren(el('span', { class: 'ka-rozet orta', text: 'Önce işi yaz.' })); a.is.focus(); return; }
      veri.aksiyonlar.push(x);
      a.is.value = ''; a.sorumlu.value = ''; a.termin.value = '';
      uyari.replaceChildren();
      sorun.forEach(function (m) { uyari.appendChild(el('span', { class: 'ka-rozet orta', text: m })); });
      kaydet(); a.is.focus();
    }
    function ciz() {
      var L = veri.aksiyonlar;
      if (!L.length) { tabloKap.replaceChildren(el('p', { class: 'ka-bos', text: 'Henüz aksiyon yok. Toplantıda "kim, neyi, ne zamana?" sorusunun her cevabı bir satırdır.' })); }
      else {
        var tb = el('tbody');
        L.forEach(function (x, i) {
          var gec = x.durum !== 'Tamam' && x.termin && x.termin < bugun();
          var kutu = el('input', { type: 'checkbox', 'aria-label': x.is + ' tamamlandı' });
          kutu.checked = x.durum === 'Tamam';
          kutu.addEventListener('change', function () { x.durum = kutu.checked ? 'Tamam' : 'Açık'; kaydet(); });
          var sorun = isSorunu(x.is) || sorumluSorunu(x.sorumlu) || (x.termin ? '' : 'Termin yok');
          tb.appendChild(el('tr', x.durum === 'Tamam' ? { class: 'ka-tamam' } : null, [
            el('td', null, [kutu]),
            el('td', null, [el('strong', { text: x.is }), sorun ? el('div', { class: 'ka-kucuk ka-uyari', text: '⚠ ' + sorun }) : null]),
            el('td', { text: x.sorumlu || '–' }),
            el('td', null, [el('span', { text: trTarih(x.termin) || '–' }), gec ? el('span', { class: 'ka-rozet yuksek', text: 'Gecikti' }) : null]),
            el('td', null, [el('button', { type: 'button', class: 'ka-sil', 'aria-label': x.is + ' aksiyonunu sil', text: '×', onclick: function () { L.splice(i, 1); kaydet(); } })])
          ]));
        });
        tabloKap.replaceChildren(el('table', null, [el('thead', null, [el('tr', null, ['Bitti', 'İş', 'Sorumlu', 'Termin', ''].map(function (b) { return el('th', { text: b }); }))]), tb]));
      }
      var acik = L.filter(function (x) { return x.durum !== 'Tamam'; }).length;
      var gecik = L.filter(function (x) { return x.durum !== 'Tamam' && x.termin && x.termin < bugun(); }).length;
      var eksik = L.filter(function (x) { return isSorunu(x.is) || sorumluSorunu(x.sorumlu) || !x.termin; }).length;
      var kararSay = (veri.gundem || '').split('\n').filter(function (s) { return /^\s*karar\s*:/i.test(s); }).length;
      durum.replaceChildren(el('span', { class: 'ka-rpn', text: L.length + ' aksiyon · ' + acik + ' açık · ' + kararSay + ' karar' }));
      if (gecik) durum.appendChild(el('span', { class: 'ka-rozet yuksek', text: gecik + ' aksiyonun termini geçti: bir sonraki toplantı bunlarla açılsın.' }));
      if (eksik) durum.appendChild(el('span', { class: 'ka-rozet orta', text: eksik + ' aksiyonda sahip, termin ya da açıklık eksik.' }));
      if (L.length && !eksik && !gecik) durum.appendChild(el('span', { class: 'ka-rozet dusuk', text: 'Her aksiyonun tek sahibi ve tarihi var.' }));
      if (L.length) durum.appendChild(el('a', { class: 'ka-rozet ka-baglanti', href: pusulaAdresi(), target: '_blank', rel: 'noopener', text: 'Pusula\'ya aktar: her aksiyon sorumlusu ve termini olan bir iş olsun →' }));
    }
    // Aksiyonlar Pusula demosuna adresin # kısmında gider: # kısmı sunucuya gönderilmez, Pusula onay penceresi açar.
    function pusulaAdresi() {
      var yuk = JSON.stringify({ ad: veri.ad || '', tarih: veri.tarih || '', aksiyonlar: veri.aksiyonlar.slice(0, 30).map(function (x) { return { is: x.is, sorumlu: x.sorumlu, termin: x.termin, durum: x.durum }; }) });
      var b = ''; new TextEncoder().encode(yuk).forEach(function (x) { b += String.fromCharCode(x); });
      return 'https://ysfdurak.github.io/pusula-is-takip/#tutanak=' + btoa(b).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
    }
    function doldur() { ALANLAR.forEach(function (k) { degerKoy(g[k], veri[k] || ''); }); ciz(); }
    function kaydet() { ALANLAR.forEach(function (k) { veri[k] = g[k].value; }); kayit.yaz(); ciz(); }
    ALANLAR.forEach(function (k) { g[k].addEventListener('input', kaydet); });
    a.is.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); ekle(); } });
    function satirlar() { return (veri.gundem || '').split('\n').map(function (s) { return s.trim(); }).filter(Boolean); }
    function csvSatirlari() {
      return [['No', 'İş', 'Sorumlu', 'Termin', 'Durum', 'Toplantı', 'Toplantı tarihi']].concat(veri.aksiyonlar.map(function (x, i) {
        return [i + 1, x.is, x.sorumlu, trTarih(x.termin), x.durum, veri.ad || '', trTarih(veri.tarih)];
      }));
    }
    function epostaMetni() {
      var t = [];
      t.push('Konu: ' + (veri.ad || 'Toplantı') + ' – tutanak ve aksiyonlar (' + (trTarih(veri.tarih) || 'tarih yok') + ')', '');
      t.push('Merhaba,', '', 'Toplantının özeti ve aksiyonlar aşağıda. Yanlış ya da eksik bir şey varsa 24 saat içinde yazmanızı rica ederim.', '');
      t.push('Tarih ve saat: ' + [trTarih(veri.tarih), veri.saat].filter(Boolean).join(' ') + (veri.yer ? ' · ' + veri.yer : ''));
      if (veri.katilan) t.push('Katılanlar: ' + veri.katilan);
      if (veri.katilmayan) t.push('Katılmayanlar: ' + veri.katilmayan);
      var S = satirlar(), kar = S.filter(function (s) { return /^karar\s*:/i.test(s); }), dig = S.filter(function (s) { return !/^karar\s*:/i.test(s); });
      if (kar.length) { t.push('', 'KARARLAR'); kar.forEach(function (s) { t.push('- ' + s.replace(/^karar\s*:\s*/i, '')); }); }
      if (dig.length) { t.push('', 'GÖRÜŞÜLENLER'); dig.forEach(function (s) { t.push('- ' + s); }); }
      t.push('', 'AKSİYONLAR');
      if (!veri.aksiyonlar.length) t.push('- Aksiyon yok');
      veri.aksiyonlar.forEach(function (x, i) { t.push((i + 1) + '. ' + x.is + ' — ' + (x.sorumlu || 'sorumlu yok') + ' — ' + (trTarih(x.termin) || 'termin yok') + (x.durum === 'Tamam' ? ' (tamamlandı)' : '')); });
      t.push('', 'Bir sonraki toplantı bu aksiyonların durumuyla açılacak.', '', 'Teşekkürler,', veri.yazan || '');
      return t.join('\n');
    }
    function kopyala() {
      var m = epostaMetni();
      var bitti = function (ok) { durum.appendChild(el('span', { class: 'ka-rozet ' + (ok ? 'dusuk' : 'orta'), text: ok ? 'E-posta metni panoya kopyalandı.' : 'Kopyalanamadı; metni yazdır ekranından alabilirsin.' })); };
      try { navigator.clipboard.writeText(m).then(function () { bitti(true); }, function () { bitti(false); }); } catch (e) { bitti(false); }
    }
    function bilgiTablosu(bos) {
      var v = bos ? {} : veri;
      return tablo(['Bilgi', ''], [
        ['Toplantı', v.ad || ''], ['Tarih / saat', [trTarih(v.tarih), v.saat].filter(Boolean).join(' ')], ['Yer', v.yer || ''],
        ['Yöneten', v.yoneten || ''], ['Yazan', v.yazan || ''], ['Katılanlar', v.katilan || ''], ['Katılmayanlar', v.katilmayan || '']
      ], 'ka-bilgi' + (bos ? ' ka-bosform' : ''));
    }
    function ozet() {
      var d = el('div', null, [el('h2', { text: 'Toplantı tutanağı' }), bilgiTablosu(false)]);
      var S = satirlar();
      d.appendChild(el('h3', { text: 'Görüşülenler ve kararlar' }));
      var ul = el('ul'); (S.length ? S : ['–']).forEach(function (s) { ul.appendChild(el('li', { text: s })); }); d.appendChild(ul);
      d.appendChild(el('h3', { text: 'Aksiyonlar' }));
      var c = csvSatirlari(); d.appendChild(tablo(c[0].slice(0, 5), c.slice(1).map(function (r) { return r.slice(0, 5); })));
      d.appendChild(el('p', { class: 'ka-imza', text: 'Yöneten: ____________________     Yazan: ____________________' }));
      return d;
    }
    function bosSablon() {
      var d = el('div', null, [el('h2', { text: 'Toplantı tutanağı' }), bilgiTablosu(true), el('h3', { text: 'Görüşülenler ve kararlar' })]);
      d.appendChild(tablo(['No', 'Konu', 'Karar / sonuç'], [1, 2, 3, 4, 5].map(function (n) { return [n, '', '']; }), 'ka-bosform ka-gundem'));
      d.appendChild(el('h3', { text: 'Aksiyonlar' }));
      d.appendChild(tablo(['No', 'İş (ne yapılacak?)', 'Sorumlu (tek kişi)', 'Termin', 'Durum'], [1, 2, 3, 4, 5, 6].map(function (n) { return [n, '', '', '', '']; }), 'ka-bosform ka-aksiyon'));
      d.appendChild(el('p', { class: 'ka-imza', text: 'Yöneten: ____________________     Yazan: ____________________' }));
      return d;
    }
    doldur();
  }

  var ARACLAR = { rpn: rpnAraci, '8d': sekizDAraci, '5neden': besNedenAraci, tutanak: tutanakAraci };
  // Ölçüm: hangi araç düğmesi kullanıldı (içerik değil, yalnız iş adı). Ölçüm kapalıysa kuyruk boşa düşer.
  var IS = { 'Örneği yükle': 'ornek', 'Örneği doldur': 'ornek', 'Yazdır': 'yazdir', 'Yazdır / PDF': 'yazdir', 'Excel\'e indir (CSV)': 'csv',
    'Aksiyonları Excel\'e indir (CSV)': 'csv', 'E-posta metnini kopyala': 'eposta', 'Boş şablonu yazdır': 'sablon',
    'Satırı tabloya ekle': 'ekle', 'Aksiyonu ekle': 'ekle', '+ Bir neden daha sor': 'neden',
    'Load the example': 'ornek', 'Print': 'yazdir', 'Download for Excel (CSV)': 'csv', '+ Ask why once more': 'neden' };
  document.addEventListener('click', function (e) {
    var b = e.target && e.target.closest && e.target.closest('.ka[data-arac] button');
    if (!b) return;
    var is = IS[b.textContent.trim()];
    if (is) (window.olcumKuyruk = window.olcumKuyruk || []).push(['olay', 'arac:' + b.closest('.ka').getAttribute('data-arac') + '-' + is]);
  }, true);
  function baslat() {
    document.querySelectorAll('.ka[data-arac]').forEach(function (k) { var f = ARACLAR[k.getAttribute('data-arac')]; if (f) f(k); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', baslat); else baslat();
})();
