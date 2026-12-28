# AZiL görsel kaynakları ve dağıtım notları

## 28 Aralık 2026 — özgün görsel yenilemesi

Güncel ana dalda üç arka plan (JPG ve WebP) ve on iki kategori ikonu (PNG), yalnız matematiksel gradyanlar ile geometrik çizimlerden **yeni ve bağımsız** olarak üretildi. Her kullanıcı tarafından görülen görsel yolu, dosya biçimi, boyutu (piksel) ve ikonların saydamlığı korunmuştur. `assets/icons/` altındaki üç eski JPG kopyası da aynı yeni arka plan içeriğine güncellendi. Önceden yayımlanan sayfa ve arşiv adresleri değişmeden çalışmaya devam edebilir; geçmiş sayfaların görsel görünümü yeni grafikler nedeniyle farklı olabilir.

Üretim kodu: [`tools/generate_azil_graphics.py`](../tools/generate_azil_graphics.py). Python 3, Pillow ve NumPy gerekiyor. Kod dışarıdan görsel, font veya stok kaynak dosyası okumaz. Bu not yeni proje koduna veya görsele genel yeniden dağıtım lisansı vermez.

| Dosya grubu | Güncel durum |
|---|---|
| `backgrounds/azil-ana-sayfa-hero.{jpg,webp}` | Yeni, özgün 1920 × 850 grafik |
| `backgrounds/azil-ana-sayfa-mobil.{jpg,webp}` | Yeni, özgün 900 × 1100 grafik |
| `backgrounds/azil-projeler-banner.{jpg,webp}` | Yeni, özgün 1600 × 720 grafik |
| `icons/azil-ikon-*.png` (12 dosya) | Yeni, özgün 128 × 128 saydam PNG ikonlar |
| `icons/azil-ana-sayfa-hero.jpg`, `icons/azil-ana-sayfa-mobil.jpg`, `icons/azil-projeler-banner.jpg` | Yeni arka planların aynı içerikli uyumluluk kopyaları |

## Tarihsel kaynaklar

Önceki tasarımlarda [Abstract Technology Network Backgrounds](https://elements.envato.com/abstract-technology-network-backgorunds-WUZTUUT) (WUZTUUT) ve [Information Technology Icons](https://elements.envato.com/information-technology-icons-LM2872C) (LM2872C) Envato Elements stok paketlerinden hazırlanmış varlıklar kullanılmıştı. Güncel görseller bu dosyaların dönüştürülmüş veya yeniden çizilmiş kopyaları değildir. Tarihsel CSS sınıflarındaki `envato` adları eski sayfa kodlarıyla uyumluluk için korunmuş olabilir.

[Envato Elements lisans koşulları](https://help.elements.envato.com/hc/en-us/articles/360000628966-Envato-Elements-License) stok öğelerinin bağımsız ham varlık veya kaynak dosya olarak yeniden dağıtımına izin vermez. Bu nedenle önceki görsellerin yeniden dağıtımına izin verildiği beyan edilmez. Git geçmişindeki eski commit'ler bu değişiklikle kaldırılmamıştır.

## HANOK kitap tanıtımı

`assets/hanok/Hanok.png`, HANOK'un kapak görselinin [Hardcover Book Mockup](https://elements.envato.com/hardcover-book-mockup-B84AS23) (B84AS23) ile hazırlanmış birleşik tanıtım grafiğidir; düzenlenebilir PSD veya Affinity maket dosyası değildir. Bu görsel güncel yenilemede **değiştirilmemiştir**. İlgili proje lisansının kayıtları ayrıca doğrulanmalıdır. Kitap kapağı ve eski Envato öğeleri için bağımsız yeniden dağıtım izni verilmez.

Yukarıdaki kaynak bilgisi bir hukuki uygunluk garantisi veya üçüncü taraf hakları üzerinde lisans verme iddiası değildir.
