# Şirket Mezarlığı: 1. hafta videoları

35 Short var: 7 gün, her gün 5 Short. Dosya adları şöyle okunur: `şirket-saat-tür.mp4`. Gün 1 Nokia, Gün 2 Blockbuster, Gün 3 Kodak, Gün 4 BlackBerry, Gün 5 Yahoo, Gün 6 MySpace, Gün 7 Toys"R"Us.

| Saat  | Tür             | Önerilen başlık kalıbı                                 |
|-------|-----------------|--------------------------------------------------------|
| 08:30 | Biliyor muydun  | `<Şirket> hakkında kimsenin bilmediği şey 🪦 #shorts`   |
| 12:30 | Şok rakam       | `<Rakam>: <Şirket>'nın çöküşü tek rakamda #shorts`      |
| 16:00 | Kötü karar      | `<Şirket>'nın en pahalı kararı #shorts`                 |
| 19:00 | Uzun video      | SEO paketindeki başlık (`<şirket>-1900-uzun.mp4`)        |
| 21:00 | Fragman         | `<Şirket> nasıl öldü? Tam hikâye kanalda #shorts`       |
| 23:00 | Tartışma        | `Sen olsan ne yapardın? #shorts`                        |

## Dosyalar

| Gün | 08:30 | 12:30 | 16:00 | 21:00 | 23:00 |
|-----|-------|-------|-------|-------|-------|
| 1 | `nokia-0830-biliyor-muydun.mp4` | `nokia-1230-sok-rakam.mp4` | `nokia-1600-kotu-karar.mp4` | `nokia-2100-fragman.mp4` | `nokia-2300-tartisma.mp4` |
| 2 | `blockbuster-0830-biliyor-muydun.mp4` | `blockbuster-1230-sok-rakam.mp4` | `blockbuster-1600-kotu-karar.mp4` | `blockbuster-2100-fragman.mp4` | `blockbuster-2300-tartisma.mp4` |
| 3 | `kodak-0830-biliyor-muydun.mp4` | `kodak-1230-sok-rakam.mp4` | `kodak-1600-kotu-karar.mp4` | `kodak-2100-fragman.mp4` | `kodak-2300-tartisma.mp4` |
| 4 | `blackberry-0830-biliyor-muydun.mp4` | `blackberry-1230-sok-rakam.mp4` | `blackberry-1600-kotu-karar.mp4` | `blackberry-2100-fragman.mp4` | `blackberry-2300-tartisma.mp4` |
| 5 | `yahoo-0830-biliyor-muydun.mp4` | `yahoo-1230-sok-rakam.mp4` | `yahoo-1600-kotu-karar.mp4` | `yahoo-2100-fragman.mp4` | `yahoo-2300-tartisma.mp4` |
| 6 | `myspace-0830-biliyor-muydun.mp4` | `myspace-1230-sok-rakam.mp4` | `myspace-1600-kotu-karar.mp4` | `myspace-2100-fragman.mp4` | `myspace-2300-tartisma.mp4` |
| 7 | `toysrus-0830-biliyor-muydun.mp4` | `toysrus-1230-sok-rakam.mp4` | `toysrus-1600-kotu-karar.mp4` | `toysrus-2100-fragman.mp4` | `toysrus-2300-tartisma.mp4` |

## Uzun videolar (19:00, 16:9)

Her uzun videonun yanında iki dosya var: `-kucukresim.png` (1280×720 küçük resim) ve `-bolumler.txt` (açıklamaya yapıştırılacak bölüm zamanları).

| Gün | Video | Süre |
|-----|-------|------|
| 1 | `nokia-1900-uzun.mp4` | 9:13 |
| 2 | `blockbuster-1900-uzun.mp4` | 8:56 |
| 3 | `kodak-1900-uzun.mp4` | 8:30 |
| 4 | `blackberry-1900-uzun.mp4` | 8:51 |
| 5 | `yahoo-1900-uzun.mp4` | 8:54 |
| 6 | `myspace-1900-uzun.mp4` | 8:28 |
| 7 | `toysrus-1900-uzun.mp4` | 8:33 |

## Notlar

- Seslendirme kesintisiz anlatımla yenilendi: Microsoft'un ücretsiz "Ahmet" sesi (edge-tts), normal hızda (+%0). Cümleler artık tek parça okunuyor, kelime kelime kesilmiyor. Para kazanma başvurusundan önce kendi sesinle yeniden seslendirmen yine de önerilir.
- Videolar doorlessai/explainer-video motoruyla 30 fps olarak render edildi: Shortlar 1080×1920, uzun videolar 1920×1080. Ses -14 LUFS'e göre ayarlandı.
- Shortlar her akşam 19:00'daki uzun videoya yönlendirir. Uzun videoyu yüklemeden 21:00 ve 23:00 Shortlarını yayınlama.
- Uzun videolarda yabancı isimler (Blockbuster, Netflix, Zuckerberg, Toys"R"Us vb.) sesin doğru okuması için Türkçe telaffuzla yazıldı. Yüklemeden önce dinleyip kontrol et.
