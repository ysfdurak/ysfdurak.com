// Yönetim sayfaları: sunucuda üretilen sade HTML, dış kaynak ve betik yok.
import { DURUMLAR } from './depo.js';

const kac = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);

const STIL = `body{font-family:Segoe UI,system-ui,Arial,sans-serif;background:#f6f7f4;color:#1f2d27;margin:0}
main{max-width:980px;margin:0 auto;padding:24px 16px 48px}h1{font-size:22px;margin:4px 0 2px}h2{font-size:15px;margin:28px 0 10px}
.alt{color:#5d6b64;font-size:13px}a{color:#2c6549}table{width:100%;border-collapse:collapse;background:#fff;border:1px solid #e3e7df;border-radius:10px;font-size:13px}
td,th{padding:8px 10px;border-top:1px solid #eef0ea;text-align:left;vertical-align:top}th{color:#5d6b64;font-weight:600;border-top:0}
.sag{text-align:right}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px}
.kart{background:#fff;border:1px solid #e3e7df;border-radius:10px;padding:12px 14px}.kart b{display:block;font-size:24px}.kart span{color:#5d6b64;font-size:12px}
.cubuk{background:#d3e9c4;height:10px;border-radius:5px}.donem a{margin-right:10px}.donem a.secili{font-weight:700;color:#1f2d27;text-decoration:none}
.etiket{display:inline-block;font-size:11px;padding:2px 7px;border-radius:9px;background:#eef0ea}.etiket.yeni{background:#fde7c7}.etiket.uygulandi{background:#d3e9c4}
.tablo-kaydir{overflow-x:auto}form.fb{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}form.fb input{flex:1;min-width:160px}
@media (prefers-color-scheme:dark){body{background:#151a17;color:#e4ebe6}table,.kart{background:#1d2420;border-color:#2c352f}td,th{border-color:#2c352f}.alt,th,.kart span{color:#9aa8a0}a{color:#9fd3b0}.etiket{background:#2c352f}.etiket.yeni{background:#5b4520}.etiket.uygulandi{background:#2f4a2c}.donem a.secili{color:#e4ebe6}}`;

const sayfa = (baslik, govde) => `<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>${kac(baslik)} · Ölçüm</title><style>${STIL}</style></head><body><main>${govde}</main></body></html>`;

/** Dönemler: bugün dahil son N takvim günü. Kısa dönemler yeni yayının etkisini hemen görmek için (Aralık 2026). */
export const DONEMLER = [1, 3, 5, 7, 30, 90, 180];
export const donemAdi = (g) => (g === 1 ? 'Bugün' : `${g} gün`);
const donemSec = (yol, gun) =>
  `<p class="donem alt">Dönem: ${DONEMLER.map((g) => `<a href="${yol}?gun=${g}"${g === gun ? ' class="secili"' : ''}>${donemAdi(g)}</a>`).join('')}</p>`;

const kart = (deger, metin) => `<div class="kart"><b>${kac(deger)}</b><span>${kac(metin)}</span></div>`;

/** Saniyeyi okunur süreye çevirir: 45 → "45 sn", 130 → "2 dk 10 sn". */
export function sureYaz(sn) {
  sn = Math.max(0, Math.round(Number(sn) || 0));
  if (sn < 60) return `${sn} sn`;
  const dk = Math.floor(sn / 60), kalan = sn % 60;
  return kalan ? `${dk} dk ${kalan} sn` : `${dk} dk`;
}

const tarihYaz = (iso) => new Intl.DateTimeFormat('tr-TR', { timeZone: 'Europe/Istanbul', day: 'numeric', month: 'long', year: 'numeric' }).format(new Date(iso));
const botNotu = (b) =>
  b && b.oturum
    ? `<p class="alt">Bot temizliği (${kac(tarihYaz(b.tarih))}): etkileşimsiz ${b.oturum.toLocaleString('tr-TR')} oturum (${b.olay.toLocaleString('tr-TR')} olay) sayımdan çıkarıldı ve ayrı tabloda saklanıyor. Bu tarihten önceki sayılar artık yeni kuralla aynı (yalnız gerçek etkileşimli ziyaret).</p>`
    : '';

/** Ölçüm sağlığı hücresi: son sentetik test kaydı (.github/workflows/olcum-saglik.yml). 26 saatten eskiyse kırmızı. */
export function saglikHucre(a, iso, o = {}) {
  // Kendi ölçümünü tutan proje (Pusula) olcum.js kullanmaz; sentetik test oraya girmez. Burada gösterilen, özetin şu an
  // iç ağdan okunabildiğidir (bağlantı ve anahtar sağlam). Pusula'nın kendi olay kaydı ayrıca test edilmez.
  if (a.dis) return o.ulasilamadi
    ? '<span class="etiket yeni" title="Projenin kendi ölçüm özeti okunamadı (servis kapalı ya da anahtar farklı)">✗ okunamıyor</span>'
    : '<span title="Kendi ölçümü: özet iç ağdan okunabiliyor. Uçtan uca sentetik test bu projeye uygulanmaz.">✓ özet okunuyor</span>';
  if (!iso) return '<span class="alt" title="Bu projeden henüz ölçüm testi kaydı yok">–</span>';
  const saat = (Date.now() - new Date(iso).getTime()) / 3600e3;
  const ne = saat < 1 ? 'az önce' : saat < 48 ? `${Math.floor(saat)} sa önce` : `${Math.floor(saat / 24)} gün önce`;
  return saat > 26 ? `<span class="etiket yeni" title="Son başarılı test ${kac(iso)}">✗ ${ne}</span>` : `<span title="Son başarılı test ${kac(iso)}">✓ ${ne}</span>`;
}
export function saglikNotu(b) {
  if (!b?.kesinti) return '';
  return `<p class="etiket yeni" style="display:block;padding:8px 10px">Ölçüm testi ${Math.floor(b.saat)} saattir gelmiyor. Sıfır ziyaret bu durumda "kimse gelmedi" demek olmayabilir: olcum-saglik iş akışına ve olcum.js'e bak.</p>`;
}

export function anaSayfa(projeler, ozet, gun, { kurulumlar = [], surumler = [], botTemizligi = null, saglik = { son: {}, bekci: null }, indirme = null } = {}) {
  const satirlar = Object.entries(projeler)
    .filter(([k]) => !k.startsWith('_'))
    .map(([k, a]) => {
      const o = ozet.find((x) => x.proje === k) || {};
      const notu = a.dis ? ` <span class="etiket">${o.ulasilamadi ? 'ulaşılamadı' : 'kendi ölçümü'}</span>` : '';
      return `<tr><td><a href="/yonetim/p/${encodeURIComponent(k)}?gun=${gun}">${kac(a.ad || k)}</a>${notu}</td>
<td class="sag">${o.ziyaretci ?? 0}</td><td class="sag">${o.geriDonen ?? 0}</td><td class="sag" style="white-space:nowrap">${o.kanallar ? kanalKisa(o.kanallar, o.kuruluKisi) : '–'}${o.kuran ? ` · <b title="Bu dönemde uygulamayı cihazına kuran kişi">${o.kuran} yeni kurulum</b>` : ''}</td><td class="sag">${o.ortOturumSn == null ? '–' : sureYaz(o.ortOturumSn)}</td>
<td class="sag">${o.geriBildirim ?? 0}${o.yeniGeriBildirim ? ` <span class="etiket yeni">${o.yeniGeriBildirim} yeni</span>` : ''}</td>
<td class="sag">${o.ortPuan ?? '–'}</td>
<td class="sag">${o.hata?.tur ? `<span class="etiket yeni" title="${o.hata.adet} kez">${o.hata.tur} tür</span>` : a.dis ? '–' : '0'}</td>
<td class="sag" style="white-space:nowrap">${saglikHucre(a, saglik.son?.[k], o)}</td></tr>`;
    })
    .join('');
  return sayfa(
    'Projeler',
    `<p class="alt"><b>ysfdurak.com</b> · ortak ölçüm</p><h1>Projeler</h1>${donemSec('/yonetim', gun)}${saglikNotu(saglik.bekci)}${botNotu(botTemizligi)}
<div class="tablo-kaydir"><table><tr><th>Proje</th><th class="sag">Ziyaretçi</th><th class="sag">Geri dönen</th><th class="sag" title="Bütün oturumların mobil ve masaüstü payı (kurulu uygulama dahil); kurulu uygulamayı (PWA) açan kişi; yeni kurulum: bu dönemde cihazına kuran kişi">Mobil · Masaüstü</th><th class="sag">Ort. oturum</th><th class="sag">Geri bildirim</th><th class="sag">Ort. puan</th><th class="sag" title="Tarayıcıda yakalanan JavaScript hatası (farklı ileti sayısı)">Hata</th><th class="sag" title="Günlük ölçüm testi: gerçek tarayıcı sayfayı açtı ve kaydı buraya ulaştı mı? 26 saatten eskiyse kırmızı. Sayımlara girmez.">Ölçüm testi</th></tr>${satirlar}</table></div>
<p class="alt">Kişiler tarayıcıda üretilen rastgele bir kimliğin sunucuda yeniden karıştırılmış hâliyle sayılır; ad, e-posta, IP ya da girilen içerik tutulmaz. <a href="/yonetim/ozet.json?gun=${gun}">JSON</a></p>
${indirmeBolumu(projeler, indirme, gun)}
${kurulumBolumu(projeler, kurulumlar, surumler, gun)}`,
  );
}

/** İndirmeye gidenler: GitHub'ın indirme sayacının organik kısmını doğrulamak için (depo.indirmeOzeti). */
export function indirmeBolumu(projeler, t, gun) {
  if (!t) return '';
  const projeAdi = (k) => projeler[k]?.ad || k;
  const liste = (o, ad = (x) => x) =>
    Object.entries(o).sort((a, b) => b[1] - a[1]).map(([k, n]) => `${kac(ad(k))} ${n}`).join(', ');
  const satirlar = t.hedefler.length
    ? t.hedefler.map((h) => `<tr><td>${kac(h.hedef)}</td><td class="sag">${h.kisi}</td><td class="sag">${h.tik}</td>
<td>${liste(h.projeler, projeAdi)}</td><td>${liste(h.kaynaklar)}</td></tr>`).join('')
    : '<tr><td colspan="5">Bu dönemde indirme bağlantısına tıklayan olmadı.</td></tr>';
  return `<h2 id="indirme">İndirmeye gidenler</h2>
<p class="alt">Sitede ya da uygulamada bir sürüm sayfasına (github.com/ysfdurak/&lt;depo&gt;/releases) veya kurulum dosyasına tıklayan kişi. GitHub'ın indirme sayacı bizim doğrulama indirmelerimizi ve botları da sayar; bu sayı yalnız sayfayla gerçekten etkileşen ziyaretçidir. GitHub'daki aramadan ya da doğrudan depoya gelenler burada görünmez: ikisinin farkı o yoldan gelen indirmedir. Son ${gun} gün, toplam <b>${t.kisi}</b> kişi.</p>
<div class="tablo-kaydir"><table><tr><th>Depo</th><th class="sag">Kişi</th><th class="sag">Tıklama</th><th>Nereden (kişi)</th><th>Oturumun kaynağı</th></tr>${satirlar}</table></div>
<p class="alt"><a href="/yonetim/indirme.json?gun=${gun}">JSON</a></p>`;
}

export const KANAL_ADI = { mobil: 'Mobil', masaustu: 'Masaüstü', bilinmiyor: 'Bilinmiyor' };
export function kanalSatirlari(k) {
  if (!k?.length) return '<tr><td class="alt" colspan="6">Henüz veri yok.</td></tr>';
  const satir = (ad, x, pay) => `<tr><td>${ad}</td><td class="sag">${x.kisi}</td><td class="sag">${x.oturum}</td><td class="sag">${pay}</td><td class="sag">${sureYaz(x.ortOturumSn)}</td><td class="sag">${x.toplamDk}</td></tr>`;
  return k.map((x) => satir(KANAL_ADI[x.kanal] ?? kac(x.kanal), x, `%${x.payYuzde}`)
    + (x.kurulu ? satir('<span class="alt">&nbsp;&nbsp;↳ bunun kurulu uygulamadan olanı</span>', x.kurulu, '') : '')).join('');
}
/** Ana liste için kısa yazım: "%67 · %33 · 1 kişi kurulu uygulamadan". Paylar bütün oturumların cihazıdır; kurulu ayrı bir pay değildir. */
const kanalKisa = (k = [], kurulu = 0) => {
  const pay = (ad) => k.find((x) => x.kanal === ad)?.payYuzde ?? 0;
  return `%${pay('mobil')} · %${pay('masaustu')}${kurulu ? ` · ${kurulu} kişi kurulu uygulamadan` : ''}`;
};

const saatYaz = (iso) => new Intl.DateTimeFormat('tr-TR', { timeZone: 'Europe/Istanbul', day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' }).format(new Date(iso));
/** Her ziyaret ayrı satır: ne zaman, kaçıncı kişi, hangi cihaz, sırayla açtığı ekranlar ve süreleri. */
export function ziyaretBolumu(liste = []) {
  if (!liste.length) return '';
  const adim = (a) => `${kac(a.ad)} <span class="alt">${sureYaz(a.sn)}</span>`;
  const yol = (l) => {
    if (l.length <= 12) return l.map(adim).join(' → ');
    return `${l.slice(0, 10).map(adim).join(' → ')}<details><summary class="alt">${l.length - 10} ekran daha</summary>→ ${l.slice(10).map(adim).join(' → ')}</details>`;
  };
  const satir = (z) => `<tr><td style="white-space:nowrap">${saatYaz(z.basla)}</td><td style="white-space:nowrap">Kişi ${z.kisi}</td><td>${KANAL_ADI[z.cihaz] ?? 'Bilinmiyor'}${z.kurulu ? '<br><span class="alt">kurulu uygulama</span>' : ''}${z.kurdu ? '<br><span class="alt">cihazına kurdu</span>' : ''}</td><td class="sag" style="white-space:nowrap">${sureYaz(z.sn)}</td><td>${z.adimlar.length ? yol(z.adimlar) : '<span class="alt">Ekran kaydı yok</span>'}</td></tr>`;
  return `<h2>Ziyaretler: kim nereyi gezdi?</h2><div class="tablo-kaydir"><table><tr><th>Başladı</th><th>Kişi</th><th>Cihaz</th><th class="sag">Süre</th><th>Sırayla açtığı ekranlar</th></tr>${liste.map(satir).join('')}</table></div>
<p class="alt">Bu dönemin son ${liste.length} ziyareti, en yenisi üstte. "Kişi 1" yalnız bu sayfadaki sıradır, kim olduğu bilinmez; aynı numara aynı tarayıcıdır. Başka tarayıcı ya da cihaz ayrı kişi sayılır. Ekranın yanındaki süre, o açılışta etkin geçen süredir.</p>`;
}

/** Çok sayfalı site için ek bölümler: giriş sayfaları, sayfa geçişleri, çıkışlar, uygulamaya geçiş, arama. */
export function siteBolumu(t) {
  const bos = (n, m) => `<tr><td colspan="${n}" class="alt">${m}</td></tr>`;
  const kaynak = (g) => g.kaynaklar.map((k) => `${kac(k.kaynak)} ${k.oturum}`).join(' · ');
  const girisler = t.girisler.length
    ? t.girisler.map((g) => `<tr><td>${kac(g.ad)}</td><td class="sag">${g.oturum}</td><td class="sag">%${g.tekSayfaYuzde}</td><td class="sag">%${g.uygulamaYuzde}</td><td class="alt">${kaynak(g)}</td></tr>`).join('')
    : bos(5, 'Henüz veri yok.');
  const gecisler = t.gecisler.length
    ? t.gecisler.map((g) => `<tr><td>${kac(g.neredenAd)}</td><td>→ ${kac(g.nereyeAd)}</td><td class="sag">${g.adet}</td></tr>`).join('')
    : bos(3, 'Henüz iki sayfa gezen oturum yok.');
  const cikislar = t.cikislar.length
    ? t.cikislar.map((c) => `<tr><td>${kac(c.ad)}</td><td class="sag">${c.oturum}</td></tr>`).join('')
    : bos(2, 'Henüz veri yok.');
  const uyg = t.uygulamaya.length
    ? t.uygulamaya.map((u) => `<tr><td>${kac(u.ad)}</td><td>→ ${kac(u.uygulama)}</td><td class="sag">${u.kisi}</td><td class="sag">${u.oturum}</td></tr>`).join('')
    : bos(4, 'Henüz uygulamaya geçiş yok.');
  const terimler = (arr, sonucVar) => arr.length
    ? arr.map((a) => `<tr><td>${kac(a.terim)}</td><td class="sag">${a.adet}</td>${sonucVar ? `<td class="sag">${a.sonuc}</td>` : ''}</tr>`).join('')
    : bos(sonucVar ? 3 : 2, 'Henüz arama yok.');
  if (t.tam === false) {
    // Uygulama yolculuğu (projeler.json "yolculuk": true): site arama ve uygulamaya geçiş bölümleri yok.
    return `<h2>Giriş ekranları: uygulamaya nereden girdiler?</h2>
<div class="tablo-kaydir"><table><tr><th>İlk ekran</th><th class="sag">Oturum</th><th class="sag">Tek ekranda çıkan</th><th>En sık kaynak</th></tr>${t.girisler.length
    ? t.girisler.map((g) => `<tr><td>${kac(g.ad)}</td><td class="sag">${g.oturum}</td><td class="sag">%${g.tekSayfaYuzde}</td><td class="alt">${kaynak(g)}</td></tr>`).join('')
    : bos(4, 'Henüz veri yok.')}</table></div>
<h2>Ekran geçişleri: hangi yolu izlediler?</h2>
<div class="tablo-kaydir"><table><tr><th>Nereden</th><th>Nereye</th><th class="sag">Adet</th></tr>${gecisler}</table></div>
<h2>Nerede bıraktılar? Oturumun son ekranı</h2>
<table><tr><th>Son ekran</th><th class="sag">Oturum</th></tr>${cikislar}</table>
<p class="alt">Bir derste çok bırakılma varsa ders zor, uzun ya da kafa karıştırıcı olabilir; o dersin süresine de bak.</p>${t.uygulamaya.length ? `
<h2>Başka bir uygulamaya geçiş</h2>
<div class="tablo-kaydir"><table><tr><th>Ekran</th><th>Uygulama</th><th class="sag">Kişi</th><th class="sag">Oturum</th></tr>${uyg}</table></div>` : ''}`;
  }
  return `<h2>Giriş sayfaları: siteye nereden girdiler?</h2>
<div class="tablo-kaydir"><table><tr><th>İlk sayfa</th><th class="sag">Oturum</th><th class="sag">Tek sayfada çıkan</th><th class="sag">Uygulamaya geçen</th><th>En sık kaynak</th></tr>${girisler}</table></div>
<p class="alt">"Tek sayfada çıkan": yalnız o sayfayı görüp ayrılan oturumların oranı. "Uygulamaya geçen": aynı oturumda bir uygulamaya tıklayanların oranı.</p>
<h2>Sayfa geçişleri: hangi yolu izlediler?</h2>
<div class="tablo-kaydir"><table><tr><th>Nereden</th><th>Nereye</th><th class="sag">Adet</th></tr>${gecisler}</table></div>
<h2>Rehber ve proje sayfasından uygulamaya geçiş</h2>
<div class="tablo-kaydir"><table><tr><th>Sayfa</th><th>Uygulama</th><th class="sag">Kişi</th><th class="sag">Oturum</th></tr>${uyg}</table></div>
<h2>Çıkış sayfaları: siteden nerede ayrıldılar?</h2>
<table><tr><th>Son sayfa</th><th class="sag">Oturum</th></tr>${cikislar}</table>
<h2>Site içi arama</h2>
<p class="alt">Yalnız aranan kelime saklanır, kimin aradığı saklanmaz. E-posta, adres ya da telefona benzeyen aramalar hiç kaydedilmez.</p>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))"><div><h3>En çok arananlar</h3><table><tr><th>Kelime</th><th class="sag">Adet</th><th class="sag">Sonuç</th></tr>${terimler(t.aramalar, true)}</table></div>
<div><h3>Aranıp bulunamayanlar</h3><table><tr><th>Kelime</th><th class="sag">Adet</th></tr>${terimler(t.bulunamayan, false)}</table><p class="alt">Yeni rehber konusu için en doğrudan işaret.</p></div></div>`;
}

export function projeSayfasi(ad, s) {
  const yol = `/yonetim/p/${encodeURIComponent(s.proje)}`;
  const max = Math.max(1, ...s.gunluk.map((d) => d.ziyaretci));
  const cubuklar = s.gunluk
    .map(
      (d) => `<div title="${d.gun}: ${d.ziyaretci} ziyaretçi" style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;height:110px">
<div style="background:#2c6549;border-radius:3px 3px 0 0;height:${Math.round((d.ziyaretci / max) * 100)}%;min-height:${d.ziyaretci ? 2 : 0}px"></div></div>`,
    )
    .join('');
  const ilk = s.huni[0]?.kisi || 1;
  const huniSatirlari = (adimlar) => adimlar
    .map((h) => `<tr><td>${kac(h.adim)}</td><td class="sag">${h.kisi}</td><td style="width:40%"><div class="cubuk" style="width:${Math.round((h.kisi / ilk) * 100)}%"></div></td></tr>`)
    .join('');
  const yan = s.huni.filter((h) => h.yan);
  const huni = huniSatirlari(s.huni.filter((h) => !h.yan));
  const yanYol = yan.length
    ? `<h3 style="font-size:15px">Ayrı giriş yolu: ders okuma sayfası</h3><p class="alt">Çoğunlukla Google'dan gelinir. Uygulamayı doğrudan açan kişi bu sayfalara uğramaz; buradaki 0 kayıp değildir.</p><table>${huniSatirlari(yan)}</table>`
    : '';
  const bos = (n, m) => `<tr><td colspan="${n}" class="alt">${m}</td></tr>`;
  const ekranlar = s.ekranlar.length
    ? s.ekranlar.map((e) => `<tr><td>${kac(e.ad)}${e.tanimsiz ? ' <span class="alt" title="Bu ad projeler.json → ekranlar listesinde yok: gelen ad ile kayıttaki ad eşleşmiyor olabilir.">(kayıtta adı yok)</span>' : ''}</td><td class="sag">${e.kisi}</td><td class="sag">${e.goruntulenme}</td><td class="sag" style="white-space:nowrap">${sureYaz(e.ortSn)}</td><td class="sag">${e.toplamDk}</td></tr>`).join('')
    : bos(5, 'Henüz ekran verisi yok.');
  const olaylar = s.olaylar.length
    ? s.olaylar.map((o) => `<tr><td>${kac(o.ad)}</td><td class="sag">${o.kisi}</td><td class="sag">${o.adet}</td></tr>`).join('')
    : bos(3, 'Henüz işlem yok.');
  const ADLAR = { masaustu: 'masaüstü', mobil: 'mobil', tr: 'Türkçe', en: 'İngilizce' };
  const liste = (arr, k) => (arr.length ? arr.map((x) => `${kac(ADLAR[x[k]] ?? x[k])} <b>${x.kisi ?? x.oturum}</b>`).join(' · ') : '–');
  const durumSec = (f) =>
    `<select name="durum">${Object.entries(DURUMLAR).map(([k, v]) => `<option value="${k}"${k === f.durum ? ' selected' : ''}>${v}</option>`).join('')}</select>`;
  const fb = s.geriBildirim.liste.length
    ? s.geriBildirim.liste
        .map(
          (f) => `<tr><td style="white-space:nowrap">${kac(f.tarih)}<br><span class="etiket ${kac(f.durum)}">${kac(DURUMLAR[f.durum] || f.durum)}</span></td>
<td>${f.puan ? '★'.repeat(f.puan) + '☆'.repeat(5 - f.puan) + '<br>' : ''}${f.metin ? `<div style="white-space:pre-wrap">${kac(f.metin)}</div>` : ''}
<div class="alt">${f.ekranAdi ? 'Ekran: ' + kac(f.ekranAdi) : ''}${f.dil ? ' · ' + kac(f.dil.toUpperCase()) : ''}${f.iletisim ? ' · Dönüş: <b>' + kac(f.iletisim) + '</b>' : ''}</div>
<form class="fb" method="post" action="/yonetim/geri-bildirim/${f.id}">${durumSec(f)}<input name="not" maxlength="1000" placeholder="Ne yaptım? (ör. sürüm 1.4'te düzeltildi)" value="${kac(f.not_metni)}"><input type="hidden" name="don" value="${kac(yol + '?gun=' + s.gun)}"><button>Kaydet</button></form></td></tr>`,
        )
        .join('')
    : bos(2, 'Henüz geri bildirim yok.');
  const h = s.hatalar || { kisi: 0, liste: [] };
  const hatalar = h.liste.length
    ? h.liste
        .map((x) => `<tr><td><code>${kac(x.mesaj)}</code><div class="alt">${x.yer ? kac(x.yer) : 'yer bilinmiyor'}${x.ekran ? ' · Ekran: ' + kac(x.ekran) : ''}</div></td>
<td class="sag">${x.adet}${x.mobil ? `<div class="alt">${x.mobil} mobil</div>` : ''}</td><td class="sag" style="white-space:nowrap">${kac(tarihYaz(x.son))}</td></tr>`)
        .join('')
    : bos(3, 'Bu dönemde tarayıcı hatası yakalanmadı.');
  return sayfa(
    ad,
    `<p class="alt"><a href="/yonetim?gun=${s.gun}">← Projeler</a></p><h1>${kac(ad)}</h1>${donemSec(yol, s.gun)}
<div class="grid">${kart(s.ziyaretci, 'ziyaretçi')}${kart(s.oturum, 'oturum')}${kart(s.geriDonen, 'farklı günde geri dönen')}${kart(sureYaz(s.ortOturumSn), 'ortalama aktif süre / oturum')}${kart(s.geriBildirim.ortPuan ?? '–', `ortalama puan (${s.geriBildirim.adet} geri bildirim)`)}</div>
<h2>Günlük ziyaretçi</h2><div class="kart" style="display:flex;gap:2px;align-items:flex-end">${cubuklar}</div>
<h2>Huni: ziyaretçiler nereye kadar geldi?</h2><table>${huni}</table>${yanYol}
<h2>Ekranlar: nerede vakit geçirildi? (herkesin toplamı)</h2><div class="tablo-kaydir"><table><tr><th>Ekran</th><th class="sag">Kişi</th><th class="sag">Görüntülenme</th><th class="sag">Ort. süre</th><th class="sag">Toplam dk</th></tr>${ekranlar}</table></div>
<p class="alt">Süre yalnızca sekme açıkken ve kişi son 60 saniyede sayfayla etkileşimdeyken sayılır. 30 Aralık 2026'ya kadar yanda açık duran pencerenin üstünden geçen fare de süre yazdırıyordu; o güne kadarki masaüstü süreleri fazla olabilir. Sayfayı açıp hiç kaydırmadan ya da dokunmadan çıkan ziyaretler (çoğunlukla botlar) 6 Aralık 2026'dan beri sayılmıyor.</p>
${ziyaretBolumu(s.ziyaretler)}
<h2>Cihaz: mobil mi, masaüstü mü?</h2><table><tr><th>Cihaz</th><th class="sag">Kişi</th><th class="sag">Oturum</th><th class="sag">Pay</th><th class="sag">Ort. süre / oturum</th><th class="sag">Toplam dk</th></tr>${kanalSatirlari(s.kanallar)}</table>
<p class="alt">Her oturum mobil ya da masaüstüdür (ekran genişliğine göre, 760 px ve altı mobil); paylar 100'e tamamlanır. Kurulu uygulama, o cihazın içinden uygulama penceresinde açılan oturumlardır (kaynak "pwa"), ayrıca toplanmaz. Kurulum anı aşağıda "Uygulamayı cihazına kurdu" işlemidir (31 Aralık 2026'dan beri; Chrome ve Edge bildirir, iPhone ve Safari bildirmez).</p>
${s.site ? siteBolumu(s.site) : ''}
<h2>İşlemler: neleri denediler?</h2><table><tr><th>İşlem</th><th class="sag">Kişi</th><th class="sag">Adet</th></tr>${olaylar}</table>
<h2>Nereden geldiler, nasıl açtılar?</h2><table><tr><td>Kaynak <span class="alt">(oturum)</span></td><td>${liste(s.kaynaklar, 'kaynak')}</td></tr><tr><td>Cihaz <span class="alt">(kişi)</span></td><td>${liste(s.cihazlar, 'cihaz')}</td></tr><tr><td>Dil <span class="alt">(kişi)</span></td><td>${liste(s.diller, 'dil')}</td></tr></table>
<p class="alt">Kaynak oturum sayar: aynı kişi iki kez gelirse iki sayılır. Cihaz ve dil kişi sayar; dil değiştiren kişi iki dilde de sayılır, bu yüzden toplam kişi sayısını geçebilir.</p>
<h2>Tarayıcı hataları: kullanıcının ekranında ne patladı?</h2><p class="alt">${h.kisi ? `Bu dönemde ${h.kisi} kişi en az bir hatayla karşılaştı.` : ''} Yalnız ileti ve dosya:satır saklanır; iletideki kullanıcı metni "…" ile silinir, kişiyle ilişkilendirilmez. Yeni bir hata ilk görüldüğünde telefona haber gelir.</p>
<div class="tablo-kaydir"><table><tr><th>Hata</th><th class="sag">Adet</th><th class="sag">Son</th></tr>${hatalar}</table></div>
<h2>Geri bildirimler</h2><p class="alt">Durumu "Uygulandı" yapıp ne değiştirdiğini yazarsan, bu kayıt vaka sayfasındaki "geri bildirimden değişikliğe" bölümünün kaynağı olur.</p>
<div class="tablo-kaydir"><table>${fb}</table></div>
<p class="alt"><a href="${yol}.json?gun=${s.gun}">JSON</a></p>`,
  );
}

/** Kendi ölçümü olan proje (ör. Pusula): özet iç ağdan okunur; geri bildirim durumu o uygulamanın kendi sayfasında yönetilir. */
export function disProjeSayfasi(ayar, proje, s, gun) {
  const ad = ayar.ad || proje;
  const yol = `/yonetim/p/${encodeURIComponent(proje)}`;
  const kendi = ayar.dis?.sayfa ? ` · <a href="${kac(ayar.dis.sayfa)}">Uygulamanın kendi sayfası</a>` : '';
  const ust = `<p class="alt"><a href="/yonetim?gun=${gun}">← Projeler</a>${kendi}</p><h1>${kac(ad)}</h1>${donemSec(yol, gun)}`;
  if (!s) return sayfa(ad, `${ust}<p>Özet okunamadı: uygulama kapalı olabilir ya da okuma anahtarı (${kac(ayar.dis?.anahtar || '')}) iki tarafta aynı değil.</p>`);
  const max = Math.max(1, ...s.gunluk.map((d) => d.ziyaretci));
  const cubuklar = s.gunluk
    .map((d) => `<div title="${kac(d.gun)}: ${d.ziyaretci} ziyaretçi" style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;height:110px">
<div style="background:#2c6549;border-radius:3px 3px 0 0;height:${Math.round((d.ziyaretci / max) * 100)}%;min-height:${d.ziyaretci ? 2 : 0}px"></div></div>`)
    .join('');
  const ilk = s.huni[0]?.kisi || 1;
  const huni = s.huni.map((h) => `<tr><td>${kac(h.adim)}</td><td class="sag">${h.kisi}</td><td style="width:40%"><div class="cubuk" style="width:${Math.round((h.kisi / ilk) * 100)}%"></div></td></tr>`).join('');
  const bos = (n, m) => `<tr><td colspan="${n}" class="alt">${m}</td></tr>`;
  const oz = s.ozellikler.length
    ? s.ozellikler.map((o) => `<tr><td>${kac(o.ad)}</td><td>${o.kanal === 'claude' ? 'Claude' : 'Web'}</td><td class="sag">${o.kisi}</td><td class="sag">${o.kullanim}</td></tr>`).join('')
    : bos(4, 'Henüz kullanım yok.');
  const fb = s.geriBildirim.son.length
    ? s.geriBildirim.son.map((f) => `<tr><td style="white-space:nowrap">${kac(f.tarih)}</td><td>${f.puan ? '★'.repeat(f.puan) + '☆'.repeat(5 - f.puan) + '<br>' : ''}${f.metin ? `<div style="white-space:pre-wrap">${kac(f.metin)}</div>` : ''}<div class="alt">${f.ekran ? 'Ekran: ' + kac(f.ekran) : ''}${f.kanal === 'claude' ? ' · Claude' : ''}</div></td></tr>`).join('')
    : bos(2, 'Henüz geri bildirim yok.');
  return sayfa(
    ad,
    `${ust}<p class="alt">Bu projenin ölçümü kendi sunucusunda (giriş yapan demo kullanıcıları, takma kimlikle); burada iç ağdan okunan özeti görüyorsun.</p>
<div class="grid">${kart(s.ziyaretci, 'ziyaretçi')}${kart(s.yeniDemoAlani, 'yeni demo alanı')}${kart(s.geriDonen, 'farklı günde geri dönen')}${kart(s.claudeKullanan, "Claude'dan kullanan")}${kart(s.geriBildirim.ortalamaPuan ?? '–', `ortalama puan (${s.geriBildirim.adet} geri bildirim)`)}</div>
<h2>Günlük ziyaretçi</h2><div class="kart" style="display:flex;gap:2px;align-items:flex-end">${cubuklar}</div>
<h2>Huni</h2><table>${huni}</table>
<h2>Özellikler: neleri kullandılar?</h2><div class="tablo-kaydir"><table><tr><th>Özellik</th><th>Kanal</th><th class="sag">Kişi</th><th class="sag">Kullanım</th></tr>${oz}</table></div>
<h2>Geri bildirimler</h2><p class="alt">Durum ve not, uygulamanın kendi sayfasında tutulur.</p><div class="tablo-kaydir"><table>${fb}</table></div>
<p class="alt"><a href="${yol}.json?gun=${gun}">JSON</a></p>`,
  );
}

/** Kurum kurulumları: yöneticisi onaylayıp bildiren kurumlar ve sürüm kontrolü sayıları (src/kurulum.js). */
function kurulumBolumu(projeler, kurulumlar, surumler, gun) {
  const ad = (p) => kac(projeler[p]?.ad || p);
  const k = kurulumlar.length
    ? kurulumlar
        .map((r) => `<tr><td>${kac(r.kurum)}${r.not_metni ? `<div class="alt">${kac(r.not_metni)}</div>` : ''}</td><td>${ad(r.proje)} ${kac(r.surum)}</td>
<td>${r.iletisim ? `<a href="mailto:${kac(r.iletisim)}">${kac(r.iletisim)}</a>` : '<span class="alt">yok</span>'}</td><td>${kac(r.ilk)}${r.son !== r.ilk ? ` · ${kac(r.son)}` : ''}</td></tr>`)
        .join('')
    : '<tr><td colspan="4" class="alt">Henüz bildirim yok. Kurumlar uygulamada Tanımlar → Kurulum ve sürüm bölümünden bildirir.</td></tr>';
  const s = surumler.length
    ? surumler.map((r) => `<tr><td>${ad(r.proje)}</td><td>${kac(r.surum)}</td><td class="sag">${r.soru}</td><td class="sag">${r.gun_sayisi}</td><td>${kac(r.son)}</td></tr>`).join('')
    : '<tr><td colspan="5" class="alt">Bu dönemde sürüm kontrolü yok (varsayılan kapalıdır; açan kurumlar sayılır).</td></tr>';
  return `<h2>Kurum kurulumları</h2>
<div class="tablo-kaydir"><table><tr><th>Kurum</th><th>Proje ve sürüm</th><th>İletişim</th><th>Bildirim (ilk · son)</th></tr>${k}</table></div>
<h2>Sürüm kontrolleri · ${gun === 1 ? 'bugün' : `son ${gun} gün`}</h2>
<div class="tablo-kaydir"><table><tr><th>Proje</th><th>Kurulu sürüm</th><th class="sag">Soru</th><th class="sag">Gün</th><th>Son</th></tr>${s}</table></div>
<p class="alt">Sürüm kontrolünde yalnız gün, proje ve sürüm sayılır; IP ya da kurulum kimliği tutulmaz. "Gün" sütunu o sürümden en az bir kurulumun sorduğu gün sayısıdır. <a href="/yonetim/kurulumlar.json">JSON</a></p>`;
}
