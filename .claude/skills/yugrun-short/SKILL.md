---
name: yugrun-short
description: yugrun kanalı için yayın kaydından YouTube Short yapar (üstte kamera, altta oyun, Türkçe altyazı, küfürlere bip) ve kanal introsunu günceller. "short yap", "introyu güncelle" denince kullan.
---
# yugrun short
Kanallar: YouTube @yugrun (oyun), @yugplayzs (müzik), Kick yugrun, Instagram yugrunn.

## Short tarzı
- 1080x1920, 30 fps, yaklaşık 30-45 sn. Üst 740 px kamera, alt 1180 px oyun, arada sarı çizgi.
- Kamera ve oyun alanı kayda göre değişir: önce bir kare çıkar, koordinatları ölç (sr.py içindeki crop değerleri).
- Boş anları kes, komik yeri bırak. İlk 3 saniye beyaz kutuda kısa başlık.
- Altyazı: Poppins Black, beyaz yazı, siyah kenar, söylenen kelime sarı (#FFE100), y=900.
- Küfürler: 1000 Hz bip, altyazıda kırmızı "BİİP" kutusu. "Lan" kalır. Bip sınırını ses dalgasından ölç.
- Ses -14 LUFS. Duyulmayan sözü uydurma, altyazısız bırak. Bitince sesi tekrar yazıya döküp küfür kalmadığını denetle.

## Adımlar (short/)
1. transcribe.py: faster-whisper large-v3 ile kelime zamanları (HF_HUB_DISABLE_XET=1 gerekebilir).
2. segs.py: seçilen sahneler ve kaynak video yolu.
3. sr.py 0..3 (paralel): netleştirme (Real-ESRGAN general x4v3, sr.onnx).
4. audio.py: kesme ve bip, sonra ffmpeg loudnorm ile mix.wav.
5. comp.py CIKTI.mp4: altyazı, başlık, yakınlaştırma.
Betiklerdeki zamanlar ve altyazılar ilk short'a (eşek) aittir, her video için değiştir.

## Intro (intro/)
- 20 sn, 1920x1080, 60 fps, ortası #00FF00, kusursuz döngü. Kick logosu siyah beyaz (yeşil silinirken kaybolmasın).
- Güncelleme: @yugrun/videos sayfasını yt/videos.html olarak kaydet, mk.py kapakları indirir, 24 video seçip videos.json yaz,
  `IG=yugrunn python3 gen.py`, sonra `node shot.js r 0 1200 60 fr` ve ffmpeg.
- intro_animasyonlu.html tam sürüm, intro_sade.html sakin sürüm (shot.js i.html dosyasını okur).

## Uzun videolar (uzun/uzun.py)
1-4 saatlik 2K oyun kayıtları kullanıcının bilgisayarında (Windows, RTX 4060 8 GB, 4 TB harici disk) işlenir; buluta yüklenmez.
1. ffmpeg ve Python yoksa kur (`winget install Gyan.FFmpeg Python.Python.3.12`), sonra `pip install faster-whisper numpy`.
2. En kısa videoyla başla: `python uzun/uzun.py analiz "VIDEO"`. Kesim ve komik an listesi masaüstüne yazılır.
3. Listeleri kullanıcıya göster, onayını al. İlk videoda bir kareden kameranın yerini ölç, gerekirse `--kamera x,y,en,boy` ver.
4. `python uzun/uzun.py yap "VIDEO" --intro-an 00:12:30` (introda kameranın gösterileceği 20 sn, sansürsüz küfür olmasın).
5. Çıktıyı kontrol et: süre, ses eşzamanı, intro. Beğenirse diğer videolara geç.
Orijinallere dokunma, silme. Komik an listesi ses yükselmesine göredir, kesin değildir. Bu araç bip koymaz.
Daha az kesmek için `--bosluk 20`, daha çok kesmek için `--bosluk 8`.
