// Arama eşleştirmesi: büyük/küçük harf, Türkçe harf (ı/i, İ/I, ş/s…) ve aksan farkı aranmaz.
// Üst menüdeki arama, Rehber ve Rota sayfalarındaki arama kutuları aynı işlevi kullanır.
// Kural: arama kutusu olan sayfa kendi küçültmesini yazmaz (tr-TR küçültme "NIOSH"u "nıosh" yapar, "niosh" bulunmaz).
export const sade = (x: string) => x.toLocaleLowerCase('tr-TR').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/ı/g, 'i');
/** Yazılan her kelime metinde geçiyor mu? `hazir` önceden sade() edilmiş metindir. */
export const eslesir = (hazir: string, aranan: string) => sade(aranan).split(/\s+/).filter(Boolean).every((k) => hazir.includes(k));
