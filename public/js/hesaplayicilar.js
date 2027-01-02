// Rehberlerdeki hesaplayıcılar (TR/EN): REBA, NIOSH, Fine-Kinney, WBGT, takt, standart süre, hat dengeleme.
// İşaretleme: <div class="ka" data-hesap="reba|niosh|fk|wbgt|isik|takt|sure|hat"></div>; dil <html lang>'den okunur.
// Hesap çekirdeği (YsfHesap) arayüzden ayrıdır ve scripts/hesaplayicilar.test.mjs ile denetlenir. Veri saklanmaz, gönderilmez.
(function (kok) {
  'use strict';

  // ---------- sayı okuma ve yazma ----------
  // TR: virgül ondalık, nokta binlik (1.800 = 1800; sayfanın kendisi de böyle yazar). Tek noktalı 1.5 ondalık kabul edilir.
  // EN: nokta ondalık, virgül binlik (1,800 = 1800). 13,5 sayı sayılmaz. Binlik okunan değer ekranda ayrıca yazılır (binlikMi).
  var BINLIK_TR = /^[-−]?[1-9]\d{0,2}(\.\d{3})+(,\d+)?$/, BINLIK_EN = /^[-−]?[1-9]\d{0,2}(,\d{3})+(\.\d+)?$/;
  function binlikMi(m, en) { return (en ? BINLIK_EN : BINLIK_TR).test(String(m).trim()); }
  function sayiOku(m, en) {
    m = String(m).trim();
    if (binlikMi(m, en)) m = en ? m.replace(/,/g, '') : m.replace(/\./g, '');
    if (!en) m = m.replace(',', '.');
    m = m.replace('−', '-');
    return /^-?(\d+\.?\d*|\.\d+)$/.test(m) ? Number(m) : NaN;
  }
  // Çok değerli alan: boşluk, satır, noktalı virgül ya da "virgül + boşluk" ayırır. Bitişik virgül hiçbir zaman sessizce
  // ayırıcı sayılmaz (EN'de 13,5 iki istasyona bölünüyordu). hata: okunamayan ilk parça ve nedeni.
  function liste(m, en) {
    var p = String(m).split(/,(?=\s|$)|[\s;]+/).filter(Boolean), deger = [], binlik = [], hata = null;
    p.forEach(function (x) {
      var bitisik = en ? /,/.test(x) : /,.*,/.test(x), v = bitisik ? NaN : sayiOku(x, en);
      if (isNaN(v) && !hata) hata = { parca: x, neden: bitisik ? 'virgul' : 'sayi' };
      if (!isNaN(v) && binlikMi(x, en)) binlik.push([x, v]);
      deger.push(v);
    });
    return { deger: deger, binlik: binlik, hata: hata };
  }
  // Ekranda kaç ondalık gerekir? Değer bir sınırın üstündeyse yuvarlanmış hali de üstünde görünmeli (LI 1,003 → "1,00" ile
  // "risk artmış" yan yana yazılmasın). En çok 6 ondalık; kayan nokta farkı (1e-9) sınıra eşit sayılır.
  function basamak(v, sinir, h) {
    if (!isFinite(v)) return h;
    var f = function (x, l) { return Math.abs(x - l) < 1e-9 ? 0 : x > l ? 1 : -1; };
    for (; h < 6; h++) { var y = Number(v.toFixed(h)); if (sinir.every(function (l) { return f(y, l) === f(v, l); })) break; }
    return h;
  }
  function esitle(v, l) { return Math.abs(v - l) < 1e-9 ? l : v; }

  // ---------- hesap çekirdeği ----------
  // REBA tabloları: Hignett ve McAtamney (2000). [boyun][gövde][bacak], [ön kol][üst kol][bilek], [Skor A][Skor B]
  var REBA_A = [[[1,2,3,4],[2,3,4,5],[2,4,5,6],[3,5,6,7],[4,6,7,8]],[[1,2,3,4],[3,4,5,6],[4,5,6,7],[5,6,7,8],[6,7,8,9]],[[3,3,5,6],[4,5,6,7],[5,6,7,8],[6,7,8,9],[7,8,9,9]]];
  var REBA_B = [[[1,2,2],[1,2,3],[3,4,5],[4,5,5],[6,7,8],[7,8,8]],[[1,2,3],[2,3,4],[4,5,5],[5,6,7],[7,8,8],[8,9,9]]];
  var REBA_C = [[1,1,1,2,3,3,4,5,6,7,7,7],[1,2,2,3,4,4,5,6,6,7,7,8],[2,3,3,3,4,5,6,7,7,8,8,8],[3,4,4,4,5,6,7,8,8,9,9,9],[4,4,4,5,6,7,8,8,9,9,9,9],[6,6,6,7,8,8,9,9,10,10,10,10],[7,7,7,8,9,9,9,10,10,11,11,11],[8,8,8,9,10,10,10,10,10,11,11,11],[9,9,9,10,10,10,11,11,11,12,12,12],[10,10,10,11,11,11,11,12,12,12,12,12],[11,11,11,11,12,12,12,12,12,12,12,12],[12,12,12,12,12,12,12,12,12,12,12,12]];
  // NIOSH sıklık çarpanı: satır = kaldırma/dk; sütunlar = süre (≤1, 1-2, 2-8 saat) × (V < 75, V ≥ 75 cm)
  var NIOSH_FM = [[0.2,1,1,.95,.95,.85,.85],[0.5,.97,.97,.92,.92,.81,.81],[1,.94,.94,.88,.88,.75,.75],[2,.91,.91,.84,.84,.65,.65],[3,.88,.88,.79,.79,.55,.55],[4,.84,.84,.72,.72,.45,.45],[5,.8,.8,.6,.6,.35,.35],[6,.75,.75,.5,.5,.27,.27],[7,.7,.7,.42,.42,.22,.22],[8,.6,.6,.35,.35,.18,.18],[9,.52,.52,.3,.3,0,.15],[10,.45,.45,.26,.26,0,.13],[11,.41,.41,0,.23,0,0],[12,.37,.37,0,.21,0,0],[13,0,.34,0,0,0,0],[14,0,.31,0,0,0,0],[15,0,.28,0,0,0,0]];
  function sinirla(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function reba(g) {
    var t = sinirla(g.govde + g.govdeEk, 1, 5), n = sinirla(g.boyun + g.boyunEk, 1, 3), l = sinirla(g.bacak + g.diz, 1, 4);
    var u = sinirla(g.ustKol + g.kolAcik + g.omuz - g.destek, 1, 6), f = sinirla(g.onKol, 1, 2), w = sinirla(g.bilek + g.bilekEk, 1, 3);
    var yuk = g.yuk + g.ani, tA = REBA_A[n - 1][t - 1][l - 1], tB = REBA_B[f - 1][u - 1][w - 1], A = tA + yuk, B = tB + g.kavrama;
    var C = REBA_C[A - 1][B - 1], akt = g.sabit + g.tekrar + g.hizli, s = C + akt;
    return { govde: t, boyun: n, bacak: l, ustKol: u, onKol: f, bilek: w, yuk: yuk, tabloA: tA, tabloB: tB, A: A, B: B, C: C, aktivite: akt, skor: s, duzey: s <= 1 ? 0 : s <= 3 ? 1 : s <= 7 ? 2 : s <= 10 ? 3 : 4 };
  }
  function niosh(g) {
    var m = {
      HM: g.H <= 25 ? 1 : g.H > 63 ? 0 : 25 / g.H,
      VM: g.V > 175 ? 0 : 1 - 0.003 * Math.abs(g.V - 75),
      DM: g.D <= 25 ? 1 : g.D > 175 ? 0 : 0.82 + 4.5 / g.D,
      AM: g.A > 135 ? 0 : 1 - 0.0032 * g.A,
      FM: 0,
      CM: g.kavrama === 0 ? 1 : g.kavrama === 1 ? (g.V < 75 ? 0.95 : 1) : 0.9
    };
    NIOSH_FM.forEach(function (r) { if (r[0] === g.F) m.FM = r[1 + g.sure * 2 + (g.V >= 75 ? 1 : 0)]; });
    var rwl = 23 * m.HM * m.VM * m.DM * m.AM * m.FM * m.CM, li = rwl > 0 ? g.kg / rwl : Infinity;
    [1, 2, 3].forEach(function (l) { li = esitle(li, l); });
    return { m: m, rwl: rwl, li: li, duzey: li <= 1 ? 1 : li <= 2 ? 2 : li <= 3 ? 3 : 4 };
  }
  function fk(g) {
    var r = Math.round(g.O * g.F * g.S * 100) / 100;
    return { risk: r, duzey: r < 20 ? 0 : r < 70 ? 1 : r < 200 ? 2 : r < 400 ? 3 : 4 };
  }
  // ISO 7243:2017 Tablo A.1 (W: alışık, alışık değil). Referans, denklem ile tablodan düşük olanıdır; Duruş ile aynı (29 Aralık 2026).
  var WBGT_TABLO = { 115: [33, 32], 180: [30, 29], 300: [28, 26], 415: [26, 23], 520: [25, 20] };
  function wbgt(g) {
    var w = g.gunes ? 0.7 * g.tnw + 0.2 * g.tg + 0.1 * g.ta : 0.7 * g.tnw + 0.3 * g.tg;
    var ref = Math.min(g.alisik ? 56.7 - 11.5 * Math.log10(g.M) : 59.9 - 14.1 * Math.log10(g.M), WBGT_TABLO[g.M][g.alisik ? 0 : 1]), fark = esitle(w - ref, 0);
    // Yaş termometre buharlaşmayla serinler; glob ve kuru değerin üstünde okunuyorsa ölçüm ya da alan karışmıştır.
    return { supheli: g.tnw > g.tg || (!!g.gunes && g.tnw > g.ta), wbgt: w, ref: ref, fark: fark, duzey: fark <= -2 ? 1 : fark <= 0 ? 2 : fark <= 2 ? 3 : 4 };
  }
  function takt(g) {
    var sn = (g.vardiya * 60 - g.durus) * 60, t = sn / g.talep, kisi = g.is > 0 ? g.is / t : null;
    // Kayan nokta payı: 42 ÷ 14 tam 3 kişidir, 4 değil.
    return { sure: sn, takt: t, kisi: kisi, kisiTam: kisi == null ? null : Math.ceil(kisi - 1e-9) };
  }
  // Student-t iki yanlı %95 / %90 / %99: tam tablo yerine sayısal ters çözüm (df = 1…∞)
  function tBirikimli(t, v) { // P(|T| <= t); kapalı seri (Abramowitz ve Stegun 26.7.3-4)
    var a = Math.atan(t / Math.sqrt(v)), c = Math.cos(a), s = Math.sin(a), top, terim, k;
    if (v === 1) return 2 * a / Math.PI;
    if (v % 2) { top = terim = c; for (k = 3; k <= v - 2; k += 2) { terim *= c * c * (k - 1) / k; top += terim; } return 2 / Math.PI * (a + s * top); }
    top = terim = 1; for (k = 2; k <= v - 2; k += 2) { terim *= c * c * (k - 1) / k; top += terim; } return s * top;
  }
  function tDeger(guven, v) { var a = 0, b = 700; for (var i = 0; i < 80; i++) { var o = (a + b) / 2; if (tBirikimli(o, v) < guven) a = o; else b = o; } return (a + b) / 2; }
  function sure(g) {
    var x = g.gozlem, n = x.length, ort = x.reduce(function (a, b) { return a + b; }, 0) / n;
    var s = Math.sqrt(x.reduce(function (a, b) { return a + (b - ort) * (b - ort); }, 0) / (n - 1));
    var hata = function (k) { return tDeger(g.guven, k - 1) * s / (Math.sqrt(k) * ort); }, gerek = 2;
    while (gerek < 2000 && hata(gerek) > g.hedef) gerek++;
    var normal = ort * g.tempo / 100;
    return { n: n, ort: ort, s: s, t: tDeger(g.guven, n - 1), hata: hata(n), gerek: gerek, yeter: hata(n) <= g.hedef, normal: normal, standart: normal / (1 - g.tolerans / 100) };
  }
  // Aydınlatma: EN 12464-1:2021 bakım aydınlık düzeyi Ēm (lx) ve düzgünlük U₀ (en düşük ÷ ortalama). Satırlar, sıra ve adlar Duruş'un LUX tablosuyla
  // aynı (durus-ergonomi tools/lux-kontrol.mjs aynı değerleri denetler); rehberdeki Excel formu da bu sırayı kullanır.
  // Düzey eşikleri Duruş'un aydınlatma formuyla aynı: referansın %100, %80, %50'si; düzgünlük düşükse en az "biraz yetersiz".
  var ISIK = [[100, 0.4], [100, 0.4], [150, 0.5], [200, 0.4], [300, 0.5], [200, 0.4], [200, 0.6], [300, 0.6], [500, 0.6], [750, 0.7], [1000, 0.7]];
  function isik(g) {
    var r = ISIK[g.alan] || ISIK[0], oran = esitle(g.ort / r[0], 1), u = g.enaz > 0 ? esitle(g.enaz / g.ort, r[1]) : null;
    var duzey = oran >= 1 ? 1 : oran >= 0.8 ? 2 : oran >= 0.5 ? 3 : 4, uDusuk = u != null && u < r[1];
    if (uDusuk) duzey = Math.max(duzey, 2);
    return { ref: r[0], uRef: r[1], oran: oran, u: u, uDusuk: uDusuk, duzey: duzey, supheli: g.enaz > g.ort };
  }
  function hat(g) {
    var top = g.yuk.reduce(function (a, b) { return a + b; }, 0), enb = Math.max.apply(null, g.yuk);
    return { toplam: top, darbogaz: enb, sira: g.yuk.indexOf(enb) + 1, verim: top / (g.yuk.length * enb), enAz: Math.ceil(top / g.takt - 1e-9), saatlik: 3600 / enb, taktUstu: g.yuk.filter(function (y) { return y > g.takt + 1e-9; }).length };
  }
  var H = { REBA_A: REBA_A, REBA_B: REBA_B, REBA_C: REBA_C, NIOSH_FM: NIOSH_FM, reba: reba, niosh: niosh, fk: fk, wbgt: wbgt, ISIK: ISIK, isik: isik, takt: takt, sure: sure, hat: hat, tDeger: tDeger, sayiOku: sayiOku, binlikMi: binlikMi, liste: liste, basamak: basamak };
  kok.YsfHesap = H;
  if (typeof document === 'undefined') return;

  // ---------- arayüz ----------
  var EN = document.documentElement.lang === 'en', D = function (tr, en) { return EN ? en : tr; };
  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { if (k === 'text') n.textContent = attrs[k]; else n.setAttribute(k, attrs[k]); });
    (kids || []).forEach(function (c) { if (c) n.appendChild(c); });
    return n;
  }
  function s(v, h) { if (Number(Math.abs(v).toFixed(h)) === 0) v = 0; /* "-0,0" yazma */ return isFinite(v) ? v.toLocaleString(EN ? 'en-GB' : 'tr-TR', { minimumFractionDigits: h, maximumFractionDigits: h }) : '∞'; }
  // Sınırlardan birinin yakınında gereken kadar ondalıkla yaz
  function ss(v, h, sinir) { return s(v, basamak(v, sinir, h)); }
  function sade(v, enCok) { return v.toLocaleString(EN ? 'en-GB' : 'tr-TR', { maximumFractionDigits: enCok }); }
  function olay(ad) { (kok.olcumKuyruk = kok.olcumKuyruk || []).push(['olay', 'arac:' + ad]); }
  var RENK = ['dusuk', 'dusuk', 'orta', 'yuksek', 'yuksek'];

  // Alan türleri: sec (seçenekler [değer, metin]), kutu (işaretliyse 1), say (sayı, en az/en çok), metin (çok satır)
  var sec = function (ad, etiket, secenek, v, ipucu) { return { tur: 'sec', ad: ad, etiket: etiket, secenek: secenek, v: v, ipucu: ipucu }; };
  var kutu = function (ad, etiket, v) { return { tur: 'kutu', ad: ad, etiket: etiket, v: v || 0 }; };
  var say = function (ad, etiket, v, enaz, encok, ipucu, ek) { return Object.assign({ tur: 'say', ad: ad, etiket: etiket, v: v, enaz: enaz, encok: encok, ipucu: ipucu }, ek); }; // ek.tam: tam sayı ister; ek.kosul(form): false ise alan kapalı ve denetlenmez
  var baslik = function (m) { return { tur: 'baslik', etiket: m }; };

  var KAVRAMA3 = [[0, D('İyi: tutamaklı kasa', 'Good: handles or easy grip')], [1, D('Orta: tutamak yok ama kavranabiliyor', 'Fair: no handles but can be gripped')], [2, D('Kötü: büyük, kaygan ya da düzensiz', 'Poor: bulky, slippery or irregular')]];
  var ARAC = {
    reba: {
      ad: D('REBA hesaplayıcı', 'REBA calculator'), alt: D('Duruşu seç; Tablo A, B, C ve REBA skoru anında çıksın.', 'Pick the posture; Tables A, B, C and the REBA score update as you go.'),
      alan: [
        baslik(D('Grup A: gövde, boyun, bacaklar', 'Group A: trunk, neck, legs')),
        sec('govde', D('Gövde', 'Trunk'), [[1, D('Dik', 'Upright')], [2, D('0–20° öne ya da arkaya', '0–20° forward or backward')], [3, D('20–60° öne, ya da 20°’den fazla arkaya', '20–60° forward, or more than 20° backward')], [4, D('60°’den fazla öne', 'More than 60° forward')]], 1),
        sec('boyun', D('Boyun', 'Neck'), [[1, D('0–20° öne', '0–20° forward')], [2, D('20°’den fazla öne ya da arkaya herhangi bir eğilme', 'More than 20° forward, or any extension')]], 1),
        sec('bacak', D('Bacaklar', 'Legs'), [[1, D('İki bacağa eşit yük, yürüyor ya da oturuyor', 'Weight on both legs, walking or sitting')], [2, D('Tek bacakta ya da dengesiz', 'One leg or unstable')]], 1),
        sec('diz', D('Dizler', 'Knees'), [[0, D('Düz ya da 30°’den az bükük', 'Straight or bent less than 30°')], [1, D('30–60° bükük', 'Bent 30–60°')], [2, D('60°’den fazla bükük (oturmuyorsa)', 'Bent more than 60° (not sitting)')]], 0),
        sec('yuk', D('Yük', 'Load'), [[0, D('5 kg’dan az', 'Less than 5 kg (11 lb)')], [1, D('5–10 kg', '5–10 kg (11–22 lb)')], [2, D('10 kg’dan fazla', 'More than 10 kg (22 lb)')]], 0),
        kutu('govdeEk', D('Gövde dönük ya da yana eğik', 'Trunk twisted or side-bent')), kutu('boyunEk', D('Boyun dönük ya da yana eğik', 'Neck twisted or side-bent')), kutu('ani', D('Ani yük ya da darbe', 'Shock or rapid build-up of force')),
        baslik(D('Grup B: üst kol, ön kol, bilek (daha çok yüklenen taraf)', 'Group B: upper arm, forearm, wrist (the more loaded side)')),
        sec('ustKol', D('Üst kol', 'Upper arm'), [[1, D('20° geri ile 20° ileri arası', '20° back to 20° forward')], [2, D('20°’den fazla geri ya da 20–45° ileri', 'More than 20° back, or 20–45° forward')], [3, D('45–90° ileri', '45–90° forward')], [4, D('90°’den fazla ileri', 'More than 90° forward')]], 1),
        sec('onKol', D('Ön kol (dirsek bükülmesi)', 'Forearm (elbow flexion)'), [[1, '60–100°'], [2, D('60°’den az ya da 100°’den fazla', 'Less than 60° or more than 100°')]], 1),
        sec('bilek', D('Bilek', 'Wrist'), [[1, D('0–15° bükük', '0–15°')], [2, D('15°’den fazla bükük', 'More than 15°')]], 1),
        sec('kavrama', D('Kavrama', 'Coupling'), [[0, D('İyi: sağlam tutamak', 'Good: well-fitting handle')], [1, D('Orta: tutamak yok ama kavranabiliyor', 'Fair: no handle but can be held')], [2, D('Kötü: kavraması zor', 'Poor: hard to hold')], [3, D('Kabul edilemez: tutacak yer yok', 'Unacceptable: no handhold')]], 0),
        kutu('kolAcik', D('Kol yana açık ya da dönük', 'Arm abducted or rotated')), kutu('omuz', D('Omuz kalkık', 'Shoulder raised')), kutu('destek', D('Kol destekli ya da kişi öne yaslanmış (−1)', 'Arm supported or person leaning (−1)')), kutu('bilekEk', D('Bilek yana kırık ya da dönük', 'Wrist deviated or twisted')),
        baslik(D('Aktivite', 'Activity')),
        kutu('sabit', D('Bir bölge 1 dakikadan uzun sabit', 'A body part held still for over a minute')), kutu('tekrar', D('Dakikada 4’ten fazla küçük tekrar', 'Small movements repeated over 4 times a minute')), kutu('hizli', D('Hızlı, büyük duruş değişimi ya da dengesiz zemin', 'Rapid large posture changes or unstable base'))
      ],
      ornek: { govde: 3, boyun: 2, bacak: 1, diz: 1, yuk: 2, ustKol: 3, onKol: 2, bilek: 2, kavrama: 1, tekrar: 1 },
      hesap: function (g) {
        var r = reba(g);
        return { ana: 'REBA = ' + r.skor, renk: RENK[r.duzey], rozet: [D('Önemsiz risk: önlem gerekmiyor', 'Negligible risk: no action needed'), D('Düşük risk: önlem gerekebilir', 'Low risk: change may be needed'), D('Orta risk: inceleme ve önlem gerekli', 'Medium risk: investigate, change needed'), D('Yüksek risk: kısa sürede inceleme ve değişiklik', 'High risk: investigate and change soon'), D('Çok yüksek risk: hemen değişiklik', 'Very high risk: change now')][r.duzey],
          satir: [
            [D('Tablo A', 'Table A'), D('gövde ', 'trunk ') + r.govde + D(', boyun ', ', neck ') + r.boyun + D(', bacak ', ', legs ') + r.bacak + ' → ' + r.tabloA],
            [D('Skor A', 'Score A'), r.tabloA + ' + ' + D('yük ', 'load ') + r.yuk + ' = ' + r.A],
            [D('Tablo B', 'Table B'), D('üst kol ', 'upper arm ') + r.ustKol + D(', ön kol ', ', forearm ') + r.onKol + D(', bilek ', ', wrist ') + r.bilek + ' → ' + r.tabloB],
            [D('Skor B', 'Score B'), r.tabloB + ' + ' + D('kavrama ', 'coupling ') + g.kavrama + ' = ' + r.B],
            [D('Tablo C', 'Table C'), r.C + ' + ' + D('aktivite ', 'activity ') + r.aktivite + ' = ' + r.skor]] };
      }
    },
    niosh: {
      ad: D('NIOSH hesaplayıcı (RWL ve LI)', 'NIOSH lifting calculator (RWL and LI)'), alt: D('Ölçüleri kaldırmanın başladığı noktada al.', 'Take the measurements at the origin of the lift. Metric units: 1 in = 2.54 cm, 1 lb = 0.45 kg.'),
      alan: [
        say('kg', D('Yük (kg)', 'Load (kg)'), 10, 0.1, 200), say('H', D('H · Yatay mesafe (cm)', 'H · Horizontal distance (cm)'), 30, 0, 200, D('Ayak bileklerinin ortasından ellerin ortasına', 'From the midpoint between the ankles to the hands')),
        say('V', D('V · Ellerin yerden yüksekliği (cm)', 'V · Hand height above the floor (cm)'), 75, 0, 250), say('D', D('D · Dikey taşıma mesafesi (cm)', 'D · Vertical travel (cm)'), 25, 0, 250),
        say('A', D('A · Gövde dönme açısı (°)', 'A · Trunk twist angle (°)'), 0, 0, 180),
        sec('F', D('Dakikadaki kaldırma sayısı', 'Lifts per minute'), NIOSH_FM.map(function (r) { return [r[0], r[0] === 0.2 ? D('0,2 ya da daha az', '0.2 or less') : s(r[0], r[0] < 1 ? 1 : 0)]; }).concat([[16, D('15’ten fazla', 'More than 15')]]), 1),
        sec('sure', D('Toplam süre', 'Total duration'), [[0, D('1 saate kadar', 'Up to 1 hour')], [1, D('1–2 saat', '1–2 hours')], [2, D('2–8 saat', '2–8 hours')]], 0, D('Kısa sınıflar toparlanma ister: kaldırmadan sonra hafif iş ya da dinlenme, 1 saate kadar olan işte sürenin en az 1,2 katı, 1–2 saatlik işte en az 0,3 katı. Yoksa uzun sınıfı seç.', 'The shorter classes need recovery: light work or rest after the lifting of at least 1.2 times the work time (up to 1 hour) or 0.3 times (1–2 hours). Without it, pick the longer class.')), sec('kavrama', D('Kavrama', 'Coupling'), KAVRAMA3, 0)
      ],
      ornek: { kg: 12, H: 40, V: 15, D: 60, A: 30, F: 4, sure: 1, kavrama: 1 },
      hesap: function (g) {
        var r = niosh(g), k = Object.keys(r.m), enk = k.reduce(function (a, b) { return r.m[b] < r.m[a] ? b : a; });
        var ONLEM = { HM: D('yükü vücuda yaklaştır', 'bring the load closer to the body'), VM: D('alım yüksekliğini bel hizasına getir', 'bring the pick height to knuckle height'), DM: D('başlangıç ve varış yüksekliğini yaklaştır', 'bring origin and destination heights together'), AM: D('gövde dönmesini kaldır', 'remove the twist'), FM: D('sıklığı ya da süreyi azalt', 'reduce the frequency or the duration'), CM: D('tutamaklı kasa kullan', 'use a crate with handles') };
        var sat = k.map(function (x) { return [x, s(r.m[x], 2)]; });
        if (r.m[enk] < 1) sat.push([D('Önce bunu düzelt', 'Fix this first'), enk + ': ' + ONLEM[enk]]);
        return { ana: 'RWL = ' + s(r.rwl, 1) + ' kg · LI = ' + ss(r.li, 2, [1, 2, 3]), renk: r.duzey === 1 ? 'dusuk' : r.duzey === 4 ? 'yuksek' : 'orta', satir: sat,
          rozet: r.rwl === 0 ? D('Ölçü denklemin sınırları dışında: iş yeniden tasarlanmalı', 'Outside the limits of the equation: redesign the task') : [D('Çoğu çalışan için kabul edilebilir', 'Acceptable for most healthy workers'), D('Risk artmış: iyileştirme önerilir', 'Increased risk: improvement recommended'), D('Risk artmış: iyileştirme gerekli', 'Increased risk: improvement needed'), D('Yüksek risk: iş yeniden tasarlanmalı', 'High risk: redesign the task')][r.duzey - 1] };
      }
    },
    fk: {
      ad: D('Fine-Kinney hesaplayıcı', 'Fine-Kinney calculator'), alt: D('Üç puanı seç; risk puanı ve sınıfı çıksın.', 'Pick the three scores to get the risk score and class.'),
      alan: [
        sec('O', D('Olasılık', 'Probability'), [[0.2, D('0,2 · Hemen hemen imkânsız', '0.2 · Practically impossible')], [0.5, D('0,5 · Zayıf ihtimal', '0.5 · Conceivable but very unlikely')], [1, D('1 · Oldukça düşük ihtimal', '1 · Very unlikely')], [3, D('3 · Nadir ama olabilir', '3 · Unusual but possible')], [6, D('6 · Kuvvetle muhtemel', '6 · Quite possible')], [10, D('10 · Çok kuvvetli ihtimal', '10 · Almost certain')]], 1),
        sec('F', D('Frekans', 'Frequency of exposure'), [[0.5, D('0,5 · Yılda bir ya da daha az', '0.5 · Once a year or less')], [1, D('1 · Yılda birkaç kez', '1 · A few times a year')], [2, D('2 · Ayda bir', '2 · Monthly')], [3, D('3 · Haftada bir', '3 · Weekly')], [6, D('6 · Günde bir ya da birkaç kez', '6 · Once or a few times a day')], [10, D('10 · Sürekli, saatte birden fazla', '10 · Continuous, more than hourly')]], 1),
        sec('S', D('Şiddet', 'Severity'), [[1, D('1 · Önemsiz, ilk yardım', '1 · Minor, first aid')], [3, D('3 · Hafif, iş günü kaybı yok', '3 · Slight, no lost days')], [7, D('7 · Önemli, iş günü kaybı', '7 · Serious, lost days')], [15, D('15 · Ciddi, uzun tedavi', '15 · Very serious, long treatment')], [40, D('40 · Ölüm', '40 · One death')], [100, D('100 · Birden fazla ölüm', '100 · Several deaths')]], 1)
      ],
      ornek: { O: 3, F: 6, S: 40 },
      hesap: function (g) { var r = fk(g); return { ana: 'Risk = ' + sade(g.O, 1) + ' × ' + sade(g.F, 1) + ' × ' + g.S + ' = ' + sade(r.risk, 2), renk: RENK[r.duzey], rozet: [D('Önemsiz: mevcut kontroller sürdürülür', 'Acceptable: keep the existing controls'), D('Olası: gözetim altında tut, önlem planla', 'Possible: watch it and plan controls'), D('Önemli: planlı önlem al', 'Substantial: take planned action'), D('Yüksek: kısa sürede önlem al', 'High: act soon'), D('Tolerans gösterilemez: hemen önlem, gerekirse işi durdur', 'Very high: act now, stop the work if needed')][r.duzey], satir: [] }; }
    },
    wbgt: {
      ad: D('WBGT hesaplayıcı', 'WBGT calculator'), alt: D('Ölçümleri ve iş yükünü gir; referans değerle farkı gör.', 'Enter the readings and the workload to compare WBGT with the ISO 7243 reference value.'),
      alan: [
        sec('gunes', D('Ortam', 'Environment'), [[0, D('İç ortam ya da gölge', 'Indoors or in the shade')], [1, D('Güneş altında', 'Outdoors in direct sun')]], 0),
        say('tnw', D('Doğal yaş termometre (°C)', 'Natural wet-bulb (°C)'), 24, -20, 60), say('tg', D('Glob termometre (°C)', 'Globe temperature (°C)'), 32, -20, 100),
        say('ta', D('Kuru termometre (°C)', 'Dry-bulb, shaded (°C)'), 30, -20, 60, D('Yalnız güneş altında kullanılır', 'Only used in direct sun'), { kosul: function (f) { return !!f.gunes; } }),
        sec('M', D('İş yükü', 'Workload'), [[115, D('Dinlenme', 'Resting')], [180, D('Hafif', 'Light')], [300, D('Orta', 'Moderate')], [415, D('Ağır', 'Heavy')], [520, D('Çok ağır', 'Very heavy')]], 300),
        sec('alisik', D('Isıya alışma', 'Acclimatisation'), [[1, D('Isıya alışık', 'Acclimatised')], [0, D('Alışık değil (yeni başlayan, izinden dönen)', 'Not acclimatised (new or returning)')]], 1)
      ],
      ornek: { gunes: 0, tnw: 26, tg: 38, ta: 33, M: 415, alisik: 1 },
      hesap: function (g) { var r = wbgt(g), h = basamak(r.fark, [0, -2, 2], 1); return { uyari: r.supheli ? D('Yaş termometre glob ya da kuru değerden yüksek: değerler karışmış olabilir, ölçümü kontrol et.', 'The wet-bulb reading is above the globe or dry-bulb reading: the values may be swapped, check the measurement.') : '', ana: 'WBGT = ' + s(r.wbgt, h) + ' °C', renk: ['', 'dusuk', 'orta', 'yuksek', 'yuksek'][r.duzey], rozet: ['', D('Referans değerin altında', 'Below the reference value'), D('Referans değere yakın: su, gölge, izleme', 'Close to the reference value: water, shade, monitoring'), D('Referans aşıldı: önlem gerekli', 'Reference exceeded: controls needed'), D('Referans belirgin aşıldı: işi hafiflet, ayrıntılı değerlendir', 'Clearly exceeded: reduce the work, assess in detail')][r.duzey], satir: [[D('Referans değer', 'Reference value'), s(r.ref, h) + ' °C'], [D('Fark', 'Difference'), (r.fark > 0 ? '+' : '') + s(r.fark, h) + ' °C']] }; }
    },
    isik: {
      ad: D('Aydınlatma hesaplayıcı', 'Lighting calculator'), alt: D('Alanı seç, ölçtüğün ortalama ve en düşük lüksü gir; referansla karşılaştır.', 'Pick the area, enter your average and lowest lux readings and compare them with the reference.'),
      alan: [
        sec('alan', D('Alan / iş', 'Area / task'), [
          [0, D('Koridor, geçiş alanı · 100 lx', 'Corridor, passageway · 100 lx')], [1, D('Depo odası, stok odası · 100 lx', 'Store room, stock room · 100 lx')],
          [2, D('Raflı depo: raf arası koridor, yerde · 150 lx', 'Rack storage: aisle between racks, floor level · 150 lx')], [3, D('Açık stok alanı, rafsız · 200 lx', 'Open goods storage, no racks · 200 lx')],
          [4, D('Depo: toplama, paketleme, sevkiyat · 300 lx', 'Warehouse: picking, packing, dispatch · 300 lx')], [5, D('Yükleme rampası, yükleme-boşaltma · 200 lx', 'Loading ramp, loading and unloading · 200 lx')],
          [6, D('Kaba montaj · 200 lx', 'Rough assembly · 200 lx')], [7, D('Orta hassasiyetli montaj, makine başı · 300 lx', 'Medium-precision assembly, machine work · 300 lx')],
          [8, D('Ofis: yazma, okuma, bilgisayar · 500 lx', 'Office: writing, reading, computer · 500 lx')], [9, D('İnce montaj, dikiş, kalite kontrol · 750 lx', 'Fine assembly, sewing, quality control · 750 lx')],
          [10, D('Çok hassas montaj, renk kontrolü · 1000 lx', 'Very fine assembly, colour inspection · 1000 lx')]], 9),
        say('ort', D('Ortalama aydınlık düzeyi (lx)', 'Average illuminance (lx)'), 600, 1, 100000, D('Çalışma düzlemindeki ölçüm noktalarının ortalaması', 'Mean of the readings on the working plane')),
        say('enaz', D('En düşük ölçüm (lx)', 'Lowest reading (lx)'), 0, 0, 100000, D('Düzgünlük için; bilmiyorsan 0 bırak', 'For uniformity; leave 0 if unknown'))
      ],
      ornek: { alan: 7, ort: 660, enaz: 480 },
      hesap: function (g) {
        var r = isik(g), x = [[D('Referans (EN 12464-1)', 'Reference (EN 12464-1)'), s(r.ref, 0) + ' lx'], [D('Ortalama / referans', 'Average / reference'), (function (o) { return D('%' + o, o + '%'); })(ss(r.oran * 100, 0, [50, 80, 100]))]];
        if (r.u != null) x.push([D('Düzgünlük U₀', 'Uniformity U₀'), ss(r.u, 2, [r.uRef]) + (r.uDusuk ? ' < ' : ' ≥ ') + s(r.uRef, 2)]);
        return { uyari: r.supheli ? D('En düşük ölçüm ortalamadan büyük olamaz: değerleri kontrol et.', 'The lowest reading cannot be above the average: check the values.') : '', ana: D('Ortalama = ', 'Average = ') + ss(g.ort, 0, [r.ref, r.ref * 0.8, r.ref * 0.5]) + ' lx', renk: ['', 'dusuk', 'orta', 'yuksek', 'yuksek'][r.duzey],
          rozet: ['', D('Yeterli', 'Adequate'), r.oran >= 1 ? D('Düzeyi yeterli ama düzgünlük düşük: dağılımı düzelt', 'Level adequate but uniformity low: even out the lighting') : D('Biraz yetersiz: armatür temizliği ve arızalı lambalar', 'Slightly low: clean luminaires, replace failed lamps'), D('Yetersiz: armatür ekle ya da lokal aydınlatma koy', 'Low: add luminaires or task lighting'), D('Çok yetersiz: aydınlatma yeniden tasarlanmalı', 'Very low: the lighting needs redesigning')][r.duzey], satir: x };
      }
    },
    takt: {
      ad: D('Takt zamanı hesaplayıcı', 'Takt time calculator'), alt: D('Vardiya ve talebi gir; takt ve gereken kişi sayısı çıksın.', 'Enter the shift and the demand to get takt time and the number of people.'),
      alan: [say('vardiya', D('Vardiya (saat)', 'Shift (hours)'), 8, 0.5, 24), say('durus', D('Planlı duruşlar (dakika)', 'Planned stops (minutes)'), 60, 0, 1000, D('Mola, toplantı, planlı temizlik ve bakım; arıza ve bekleme girmez', 'Breaks, meetings, planned cleaning; not breakdowns or waiting')), say('talep', D('Vardiyadaki talep (adet)', 'Demand per shift (units)'), 1800, 1, 1e7, '', { tam: true }), say('is', D('Bir adedin toplam standart süresi (sn)', 'Total work content per unit (s)'), 50, 0, 1e6, D('Bilmiyorsan 0 bırak', 'Leave 0 if unknown'))],
      ornek: { vardiya: 8, durus: 60, talep: 1800, is: 50 },
      dogrula: function (g) { return g.vardiya * 60 <= g.durus ? D('Planlı duruşlar vardiyadan uzun olamaz.', 'Planned stops cannot be longer than the shift.') : ''; },
      hesap: function (g) { var r = takt(g), x = [[D('Kullanılabilir süre', 'Available time'), s(r.sure, 0) + D(' sn', ' s')]]; if (r.kisi != null) x.push([D('Gereken kişi', 'People needed'), ss(r.kisi, 1, [r.kisiTam - 1, r.kisiTam]) + ' → ' + s(r.kisiTam, 0)]); return { ana: 'Takt = ' + s(r.takt, r.takt < 1 ? 3 : r.takt < 100 ? 1 : 0) + D(' sn / adet', ' s per unit'), renk: 'dusuk', rozet: D('Saatte ', '') + s(3600 / r.takt, 0) + D(' adet çıkmalı', ' units an hour needed'), satir: x }; }
    },
    sure: {
      ad: D('Standart süre hesaplayıcı', 'Standard time calculator'), alt: D('Gözlemleri yapıştır; ortalama, gözlem yeterliliği ve standart süre çıksın.', 'Paste your observations to get the mean, sample size check and standard time.'),
      alan: [
        { tur: 'metin', ad: 'gozlem', etiket: D('Gözlemler (saniye)', 'Observations (seconds)'), v: '12,4  11,8  13,1  12,0  12,7', ipucu: D('Boşluk, noktalı virgül ya da satırla ayır; ondalık virgül kullanabilirsin', 'Separate with spaces or new lines; use a dot for decimals') },
        say('tempo', D('Tempo puanı (%)', 'Performance rating (%)'), 100, 40, 200), say('tolerans', D('Tolerans (%)', 'Allowance (%)'), 12, 0, 60),
        sec('guven', D('Güven düzeyi', 'Confidence level'), [[0.9, D('%90', '90%')], [0.95, D('%95', '95%')], [0.99, D('%99', '99%')]], 0.95), sec('hedef', D('Kabul edilen hata', 'Accepted error'), [[0.02, '±' + D('%2', '2%')], [0.05, '±' + D('%5', '5%')], [0.1, '±' + D('%10', '10%')]], 0.05)
      ],
      ornek: { gozlem: '12,4  11,8  13,1  12,0  12,7  11,5  12,9  13,4  12,2  11,9', tempo: 105, tolerans: 12, guven: 0.95, hedef: 0.05 },
      dogrula: function (g) { return g.gozlem.length < 2 ? D('En az 2 gözlem gir.', 'Enter at least 2 observations.') : g.gozlem.some(function (x) { return !(x > 0); }) ? D('Gözlemler sıfırdan büyük olmalı.', 'Every observation must be greater than zero.') : ''; },
      hesap: function (g) { var r = sure(g); return { ana: D('Standart süre = ', 'Standard time = ') + s(r.standart, 2) + D(' sn', ' s'), renk: r.yeter ? 'dusuk' : 'orta', rozet: r.yeter ? D('Gözlem sayısı yeterli', 'Enough observations') : D('Gözlem yetersiz: yaklaşık ', 'Not enough: about ') + (r.gerek >= 2000 ? '2000+' : r.gerek) + D(' gözlem gerekir', ' observations needed'), satir: [[D('Gözlem', 'Observations'), String(r.n)], [D('Ortalama', 'Mean'), s(r.ort, 2) + D(' sn', ' s')], [D('Standart sapma', 'Standard deviation'), s(r.s, 2) + D(' sn', ' s')], [D('Bağıl hata', 'Relative error'), (EN ? '' : '%') + s(r.hata * 100, 1) + (EN ? '%' : '')], [D('Normal süre', 'Normal time'), s(r.normal, 2) + D(' sn', ' s')]] }; }
    },
    hat: {
      ad: D('Hat dengeleme hesaplayıcı', 'Line balance calculator'), alt: D('Her kişinin ya da istasyonun yükünü gir; darboğaz ve denge verimi çıksın.', 'Enter the load of each person or station to find the bottleneck and the balance efficiency.'),
      alan: [{ tur: 'metin', ad: 'yuk', etiket: D('İstasyon yükleri (saniye, sırayla)', 'Station loads (seconds, in order)'), v: '199  113  61  38  84  41  111  263  61  97  389  93  219', ipucu: D('Boşluk ya da satırla ayır; ondalık virgül kullanabilirsin', 'Separate with spaces or new lines; use a dot for decimals') }, say('takt', D('Takt zamanı (sn)', 'Takt time (s)'), 122.7, 0.1, 1e6)],
      ornek: { yuk: '99  99  113  99  118  118  108  108  108  97  103  103  103  103  93  110  110', takt: 122.7 }, ornekAd: D('Dengelenmiş örnek', 'Rebalanced example'),
      dogrula: function (g) { return !g.yuk.length || g.yuk.some(function (x) { return !(x > 0); }) ? D('Her istasyon için sıfırdan büyük bir süre gir.', 'Enter a positive time for every station.') : ''; },
      hesap: function (g) { var r = hat(g), y = (EN ? '' : '%') + ss(r.verim * 100, 0, [100]) + (EN ? '%' : ''); return { ana: D('Denge verimi = ', 'Balance efficiency = ') + y, renk: r.taktUstu ? 'yuksek' : 'dusuk', rozet: r.taktUstu ? r.taktUstu + D(' istasyon taktın üstünde', r.taktUstu === 1 ? ' station over takt' : ' stations over takt') : D('Bütün istasyonlar takta yetişiyor', 'Every station meets takt'), satir: [[r.taktUstu ? D('Darboğaz', 'Bottleneck') : D('En yüklü istasyon', 'Busiest station'), D('istasyon ', 'station ') + r.sira + ', ' + ss(r.darbogaz, 1, [g.takt]) + D(' sn', ' s')], [D('Saatlik çıktı', 'Output per hour'), s(r.saatlik, 0)], [D('Okunan istasyon', 'Stations read'), String(g.yuk.length)], [D('En az istasyon', 'Minimum stations'), String(r.enAz)]] }; }
    }
  };

  function kur(kap) {
    var ad = kap.getAttribute('data-hesap'), A = ARAC[ad]; if (!A) return;
    var g = {}, kullanildi = false, govde = el('div', { class: 'ka-govde' }), izgara = el('div', { class: 'ka-izgara' });
    kap.replaceChildren(el('div', { class: 'ka-baslik' }, [el('strong', { text: A.ad }), el('span', { text: A.alt })]), govde);
    A.alan.forEach(function (a) {
      if (a.tur === 'baslik') { izgara.appendChild(el('p', { class: 'ka-bolum', text: a.etiket })); return; }
      var n;
      if (a.tur === 'sec') n = el('select', { name: a.ad }, a.secenek.map(function (o) { return el('option', { value: String(o[0]), text: o[1] }); }));
      else if (a.tur === 'kutu') n = el('input', { type: 'checkbox', name: a.ad });
      else if (a.tur === 'metin') n = el('textarea', { name: a.ad, rows: '2', inputmode: 'text' });
      else n = el('input', { type: 'text', inputmode: 'decimal', name: a.ad, autocomplete: 'off' });
      g[a.ad] = n; koy(a, a.v);
      izgara.appendChild(a.tur === 'kutu' ? el('label', { class: 'ka-isaret' }, [n, el('span', { text: a.etiket })])
        : el('label', { class: 'ka-alan' + (a.tur === 'metin' ? ' ka-genis' : '') }, [el('span', { class: 'ka-etiket', text: a.etiket }), n, a.ipucu ? el('span', { class: 'ka-ipucu', text: a.ipucu }) : null]));
    });
    var sonuc = el('div', { class: 'ka-sonuc', 'aria-live': 'polite' }), dokum = el('dl', { class: 'ka-dokum' });
    var ornek = el('button', { type: 'button', class: 'btn kucuk', text: A.ornekAd || D('Rehberdeki örneği yükle', 'Load the example from this guide') });
    var yazdirD = el('button', { type: 'button', class: 'btn kucuk', text: D('Yazdır', 'Print') });
    govde.append(izgara, sonuc, dokum, el('div', { class: 'ka-dugmeler' }, [ornek, yazdirD]), el('p', { class: 'ka-not', text: D('Hesap bu sayfada yapılır; girdiğin değerler kaydedilmez ve gönderilmez.', 'Everything is calculated on this page; your values are not stored or sent.') }));
    function koy(a, v) { if (a.tur === 'kutu') g[a.ad].checked = !!v; else g[a.ad].value = a.tur === 'say' && !EN ? String(v).replace('.', ',') : EN && a.tur === 'metin' ? String(v).replace(/,/g, '.') : String(v); if (a.tur === 'metin') g[a.ad].setAttribute('data-koyulan', g[a.ad].value); }
    function oku() {
      var v = {}, hata = '', binlik = [];
      var yaz = function (x) { return sade(x, 6); };
      A.alan.forEach(function (a) {
        if (a.tur === 'baslik') return;
        var n = g[a.ad], sorun = '';
        if (a.kosul) { n.disabled = !a.kosul(v); if (n.disabled) { n.removeAttribute('aria-invalid'); v[a.ad] = 0; return; } }
        if (a.tur === 'kutu') v[a.ad] = n.checked ? 1 : 0;
        else if (a.tur === 'sec') v[a.ad] = Number(n.value);
        else if (a.tur === 'metin') {
          var l = liste(n.value, EN); v[a.ad] = l.deger; binlik = binlik.concat(l.binlik);
          if (l.hata) sorun = '“' + l.hata.parca + '”: ' + (l.hata.neden === 'virgul' ? D('değerleri virgülle değil boşluk ya da ; ile ayır.', 'use a dot for decimals (13.5) and separate the values with spaces.') : D('sayı olarak okunamadı.', 'not a number.'));
        } else {
          v[a.ad] = sayiOku(n.value, EN); if (binlikMi(n.value, EN)) binlik.push([n.value.trim(), v[a.ad]]);
          if (EN && isNaN(v[a.ad]) && /^\s*-?\d+,\d+\s*$/.test(n.value)) sorun = 'use a dot for decimals (' + n.value.trim().replace(',', '.') + ').';
          else if (!(v[a.ad] >= a.enaz && v[a.ad] <= a.encok)) sorun = D(yaz(a.enaz) + ' ile ' + yaz(a.encok) + ' arasında bir sayı gir.', 'enter a number between ' + yaz(a.enaz) + ' and ' + yaz(a.encok) + '.');
          else if (a.tam && v[a.ad] % 1) sorun = D('tam sayı gir.', 'enter a whole number.');
        }
        if (sorun) { n.setAttribute('aria-invalid', 'true'); if (!hata) hata = a.etiket + ': ' + sorun; } else n.removeAttribute('aria-invalid');
      });
      // Binlik okunan değer saklanmaz: 1.275 ile 1,275'i karıştıran kullanıcı nasıl okunduğunu sonucun yanında görür.
      var not = binlik.length ? D('Nokta binlik ayırıcı sayıldı: ', 'Comma read as a thousands separator: ') + binlik.slice(0, 3).map(function (x) { return x[0] + ' = ' + String(x[1]).replace('.', EN ? '.' : ','); }).join('; ') + (binlik.length > 3 ? '…' : '') + D('. Ondalık için virgül kullan.', '. Use a dot for decimals.') : '';
      return { v: v, hata: hata || (A.dogrula ? A.dogrula(v) : ''), not: not };
    }
    function ciz() {
      var o = oku(); dokum.replaceChildren();
      if (o.hata) { sonuc.replaceChildren(el('span', { class: 'ka-rozet orta', text: o.hata }), o.not ? el('span', { class: 'ka-rozet orta', text: o.not }) : ''); return; }
      var r = A.hesap(o.v);
      sonuc.replaceChildren(el('span', { class: 'ka-rpn', text: r.ana }), el('span', { class: 'ka-rozet ' + r.renk, text: r.rozet }));
      [r.uyari, o.not].forEach(function (m) { if (m) sonuc.appendChild(el('span', { class: 'ka-rozet orta', text: m })); });
      r.satir.forEach(function (x) { dokum.append(el('dt', { text: x[0] }), el('dd', { text: x[1] })); });
    }
    govde.addEventListener('input', function () { if (!kullanildi) { kullanildi = true; olay(ad + '-kullan'); } ciz(); });
    ornek.addEventListener('click', function () {
      var yapisik = A.alan.some(function (a) { return a.tur === 'metin' && g[a.ad].value.trim() && g[a.ad].getAttribute('data-koyulan') !== g[a.ad].value; });
      if (yapisik && !kok.confirm(D('Girdiğin değerlerin yerine örnek gelsin mi?', 'Replace the values you entered with the example?'))) return;
      A.alan.forEach(function (a) { if (a.tur !== 'baslik') koy(a, a.ad in A.ornek ? A.ornek[a.ad] : a.v); }); olay(ad + '-ornek'); ciz(); });
    yazdirD.addEventListener('click', function () {
      var b = el('div', { id: 'ka-baski' }, [el('h2', { text: A.ad }), el('p', { class: 'ka-kunye', text: D('İş / istasyon: ____________________   Değerlendiren: ____________________   Tarih: ', 'Job / station: ____________________   Assessor: ____________________   Date: ') + new Date().toLocaleDateString(EN ? 'en-GB' : 'tr-TR') })]), t = el('table', {}, []);
      A.alan.forEach(function (a) { if (a.tur === 'baslik' || g[a.ad].disabled) return; var n = g[a.ad], m = a.tur === 'sec' ? n.options[n.selectedIndex].text : a.tur === 'kutu' ? (n.checked ? D('Evet', 'Yes') : D('Hayır', 'No')) : n.value; t.appendChild(el('tr', {}, [el('td', { text: a.etiket }), el('td', { text: m })])); });
      b.append(t, el('p', { text: sonuc.textContent ? Array.from(sonuc.children).map(function (c) { return c.textContent; }).join(' · ') : '' }), dokum.cloneNode(true), el('p', { text: location.origin + location.pathname }));
      document.body.appendChild(b); document.body.classList.add('ka-yazdir'); olay(ad + '-yazdir');
      var bitir = function () { document.body.classList.remove('ka-yazdir'); b.remove(); kok.removeEventListener('afterprint', bitir); };
      kok.addEventListener('afterprint', bitir); kok.print();
    });
    ciz();
  }
  function baslat() { document.querySelectorAll('.ka[data-hesap]').forEach(kur); }
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest && e.target.closest('.form-indir a[download]');
    if (a) olay('form-' + a.getAttribute('href').split('/').pop().replace('.', '-'));
  });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', baslat); else baslat();
})(typeof window !== 'undefined' ? window : globalThis);
