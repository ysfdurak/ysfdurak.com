// Rehber kümeleri: her rehber bir konu kümesine ve o konunun aracına bağlanır.
// Yeni bir rehber eklerken BURAYA da ekle (dosya adı → küme + kısa etiket); eksik kalırsa derleme durur.
export interface RehberKume {
  id: string;
  no: string;
  baslik: string;
  aciklama: string;
  /** Kümenin aracı (sitede proje sayfası ya da canlı adres). */
  arac: { ad: string; url: string };
  renk: 'teal' | 'blue' | 'purple' | 'amber' | 'rose';
}

export const REHBER_KUMELERI: RehberKume[] = [
  {
    id: 'zaman-etudu', no: '01', renk: 'teal',
    baslik: 'Zaman Etüdü, Takt Zamanı ve Hat Dengeleme',
    aciklama: 'İşi adımlara bölme, t-dağılımıyla gözlem sayısı, standart süre, Yamazumi grafiği, standart iş kombinasyon tablosu ve iş örneklemesi.',
    arac: { ad: 'Video İş Etüdü', url: 'https://zaman-etudu.ysfdurak.com/' },
  },
  {
    id: 'ergonomi', no: '02', renk: 'blue',
    baslik: 'Ergonomik Risk Analizi (REBA, RULA, KIM, NIOSH, OWAS, ROSA)',
    aciklama: 'Saha ve ofis istasyonlarında duruş ve ağırlık kaldırma risklerini uluslararası standartlarla adım adım puanlama.',
    arac: { ad: 'Duruş', url: 'https://durus.ysfdurak.com/' },
  },
  {
    id: 'isg', no: '03', renk: 'purple',
    baslik: 'İSG Risk Değerlendirmesi ve Fiziksel Ortam Ölçümleri',
    aciklama: 'Fine-Kinney risk matrisi, günlük gürültü (LEX,8h) ve titreşim (A(8)) maruziyeti, WBGT ısı stresi ve aydınlatmanın depo örnekleriyle hesaplanması.',
    arac: { ad: 'Kalkan', url: 'https://kalkan.ysfdurak.com/' },
  },
  {
    id: 'yalin', no: '04', renk: 'amber',
    baslik: 'Yalın Üretim, Kaizen, 5S ve Yetkinlik Mülakatı',
    aciklama: 'Depoda 5S denetimi, 7 israfın tespiti, sönmeyen çalışan öneri sistemi kurulumu ve STAR tekniğiyle yetkinlik mülakatı.',
    arac: { ad: 'İvme', url: 'https://ivme.ysfdurak.com/' },
  },
  {
    id: 'bakim', no: '05', renk: 'rose',
    baslik: 'Bakım, Duruş Analizi ve TPM',
    aciklama: 'Ekipman duruşlarını kayda geçirme, 6 büyük kayıp, OEE hesabı, Pareto, MTBF ve MTTR ile bakım aralığını veriye göre seçme.',
    arac: { ad: 'Nabız', url: 'https://nabiz.ysfdurak.com/' },
  },
  {
    id: 'kalite', no: '06', renk: 'teal',
    baslik: 'Kalite ve Problem Çözme (FMEA, 8D, 5 Neden)',
    aciklama: 'Hatayı olmadan öngörmek (FMEA), olmuş sorunu kalıcı çözmek (8D) ve kök nedeni veriyle bulmak (balık kılçığı, 5 Neden); depo örnekleriyle.',
    arac: { ad: 'Kalkan', url: 'https://kalkan.ysfdurak.com/' },
  },
  {
    id: 'ekip', no: '07', renk: 'blue',
    baslik: 'Ekip ve İş Takibi (Toplantı, Aksiyon)',
    aciklama: 'Toplantı tutanağı, karar ve aksiyon yazma, aksiyonları bir sonraki toplantıya kadar takip etme; depo ekibi örnekleriyle.',
    arac: { ad: 'Pusula', url: 'https://pusula.ysfdurak.com/' },
  },
  {
    id: 'excel', no: '08', renk: 'amber',
    baslik: 'Excel, Power BI ve Veri Analizi',
    aciklama: 'DÜŞEYARA ile tablolar arası arama, özet tablo (pivot) ile formülsüz raporlama ve Power BI’da DAX CALCULATE; depo ve sevkiyat örnekleri, motorda doğrulanmış formüller.',
    arac: { ad: 'Kesit Excel', url: 'https://kesit.ysfdurak.com/excel/' },
  },
  {
    id: 'proje', no: '09', renk: 'rose',
    baslik: 'Proje Planlama ve Termin Riski',
    aciklama: 'Proje bitiş tarihini tek tarih yerine olasılıkla vermek: üç noktalı tahmin, PERT ve Monte Carlo simülasyonu, %50 ve %85 tarihleri.',
    arac: { ad: 'Termin Olasılığı', url: 'https://termin.ysfdurak.com/' },
  },
];

/** Dosya adı (uzantısız) → küme ve kartta gösterilen kısa konu etiketi. */
export const REHBER_ESLEME: Record<string, { kume: string; etiket: string }> = {
  'zaman-etudu-nasil-yapilir': { kume: 'zaman-etudu', etiket: 'Standart Süre & t-Dağılımı' },
  'zaman-etudu-video-cekimi-calisan-bilgilendirme': { kume: 'zaman-etudu', etiket: 'KVKK & Saha İletişimi' },
  'takt-zamani-nedir': { kume: 'zaman-etudu', etiket: 'Takt = Süre ÷ Talep' },
  'hat-dengeleme-yamazumi': { kume: 'zaman-etudu', etiket: 'Yamazumi & Denge Verimi' },
  'standart-is-kombinasyon-tablosu': { kume: 'zaman-etudu', etiket: 'İnsan + Makine Çevrimi' },
  'is-orneklemesi-nedir': { kume: 'zaman-etudu', etiket: 'n = z²·p·(1−p) / e²' },
  'reba-nasil-hesaplanir': { kume: 'ergonomi', etiket: 'REBA Puanlama' },
  'rula-nedir-reba-farki': { kume: 'ergonomi', etiket: 'RULA & REBA Farkı' },
  'niosh-kaldirma-denklemi': { kume: 'ergonomi', etiket: 'RWL & Kaldırma İndeksi' },
  'kim-yontemi-kaldirma-tasima': { kume: 'ergonomi', etiket: 'KIM Kaldırma & Taşıma' },
  'kim-itme-cekme': { kume: 'ergonomi', etiket: 'KIM İtme & Çekme' },
  'owas-nedir': { kume: 'ergonomi', etiket: 'OWAS Duruş Kodları' },
  'ofis-ergonomisi-rosa': { kume: 'ergonomi', etiket: 'ROSA Ofis Ergonomisi' },
  'fine-kinney-risk-analizi': { kume: 'isg', etiket: 'R = O × F × Ş' },
  'gurultu-maruziyeti-hesaplama': { kume: 'isg', etiket: 'LEX,8h Gürültü' },
  'isi-stresi-wbgt': { kume: 'isg', etiket: 'WBGT Isı Stresi' },
  'aydinlatma-olcumu-nasil-yapilir': { kume: 'isg', etiket: 'Lüks & Düzgünlük U₀' },
  'titresim-maruziyeti-hesaplama': { kume: 'isg', etiket: 'A(8) Titreşim' },
  '5s-nedir': { kume: 'yalin', etiket: '5S Denetimi' },
  '7-israf-nedir': { kume: 'yalin', etiket: '7 İsraf (Muda)' },
  'kaizen-oneri-sistemi-nasil-kurulur': { kume: 'yalin', etiket: 'Kaizen Öneri Sistemi' },
  'star-teknigi-yetkinlik-mulakati': { kume: 'yalin', etiket: 'STAR Mülakat' },
  'makine-durus-analizi-oee': { kume: 'bakim', etiket: 'OEE & 6 Büyük Kayıp' },
  'mtbf-mttr-hesaplama': { kume: 'bakim', etiket: 'MTBF & MTTR' },
  'fmea-nedir': { kume: 'kalite', etiket: 'RPN = Ş × O × S' },
  '8d-nedir': { kume: 'kalite', etiket: '8D: D0–D8' },
  '5-neden-balik-kilcigi': { kume: 'kalite', etiket: 'Balık Kılçığı & 5 Neden' },
  'toplanti-tutanagi-nasil-yazilir': { kume: 'ekip', etiket: 'Tutanak & Aksiyon Listesi' },
  'duseyara-nasil-yapilir': { kume: 'excel', etiket: 'DÜŞEYARA & ÇAPRAZARA' },
  'pivot-tablo-nasil-yapilir': { kume: 'excel', etiket: 'Özet Tablo (Pivot)' },
  'dax-calculate-nasil-kullanilir': { kume: 'excel', etiket: 'DAX CALCULATE' },
  'monte-carlo-proje-suresi-tahmini': { kume: 'proje', etiket: 'Monte Carlo & PERT' },
};

export interface RehberYazi {
  ad: string;
  url: string;
  title: string;
  description: string;
  updated: string;
  kume: string;
  etiket: string;
  dakika: number;
}

/** Bütün rehber yazıları, kümeleri ve okuma süreleriyle (dakika = kelime / 200, yukarı yuvarlanır). */
export function rehberYazilari(): RehberYazi[] {
  const dosyalar = import.meta.glob<{ frontmatter: Record<string, string>; rawContent: () => string; file: string }>(
    '../pages/tr/rehber/*.md',
    { eager: true },
  );
  return Object.values(dosyalar).map((m) => {
    const ad = m.file.split('/').pop()!.replace(/\.md$/, '');
    const e = REHBER_ESLEME[ad];
    if (!e) throw new Error(`Rehber "${ad}" src/data/rehber.ts → REHBER_ESLEME içinde yok: kümesini ve etiketini ekle.`);
    const kelime = m.rawContent().split(/\s+/).filter(Boolean).length;
    return {
      ad,
      url: `/tr/rehber/${ad}/`,
      title: m.frontmatter.title,
      description: m.frontmatter.description,
      updated: m.frontmatter.updated,
      kume: e.kume,
      etiket: e.etiket,
      dakika: Math.max(1, Math.ceil(kelime / 200)),
    };
  });
}
