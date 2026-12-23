# RenewMyVilla haftalık içerik görevi

Bu klasör (`_icerik/`) GitHub Pages'te yayınlanmaz (alt çizgiyle başlayan klasörleri Jekyll atlar). Haftalık zamanlanmış görev buradaki araçlarla çalışır.

## İşletme
- RenewMyVilla: Dalaman'da villa tadilat, onarım ve kış bakımı. Hedef kitle: yılın çoğunu İngiltere'de geçiren İngiliz villa sahipleri (Dalaman, Göcek, Fethiye, Dalyan).
- Site: https://renewmyvilla.com (GitHub Pages, depo kamertulu-cmd/dalamanrenew, dal main). Blog: /blog/ (EN), /tr/blog/, /ru/blog/.
- İletişim: WhatsApp +90 850 308 06 53, renewmyvilla@gmail.com. Instagram @renewmyvilla, Facebook sayfası "Renew My Villa".
- Meta Business Suite: asset_id=1610960045424737, business_id=1610965562090852.

## Kurallar (her zaman)
- Fiyat, müşteri yorumu, referans, tamamlanmış iş, sertifika, sigorta, garanti gibi kullanıcının söylemediği hiçbir iddia yazma. Rakam/tarih/kanun bilgisi yazacaksan önce web aramasıyla doğrula; doğrulayamadığını yazma.
- 3D/Blender görselleri "3D animation" / "Illustration" diye etiketle; gerçek iş fotoğrafı gibi sunma. AI ile üretilmiş gerçekçi görsel/video kullanılmaz (kullanıcı ayrıca onaylamadıkça).
- Reklam/boost yok, para harcama yok. "Boost" pencerelerinde "Maybe later".
- Yorumlara ve mesajlara cevap verme, DM açma; sadece raporla.
- Bekleyen kullanıcı kararlarına (takvim.json → bekleyen_kullanici_karari) dokunma.
- Kullanıcıya Türkçe yaz. Siteye/sosyal medyaya giden metinler İngilizce (blog ayrıca TR ve RU).

## Haftalık akış (pazartesi sabahı)
1. `takvim.json`'u oku. `durum: "bekliyor"` olan ilk blog yazısını seç (planli tarihi geçmiş ya da bu hafta).
2. Blog yazısı:
   - `blog-src/` içindekileri bir çalışma klasörüne indir (depo dosyaları raw.githubusercontent.com/kamertulu-cmd/dalamanrenew/main/... adresinden; site sayfaları için de `blog/`, `tr/blog/`, `ru/blog/`, `sitemap.xml`). En kolayı: `git clone --depth 1 https://github.com/kamertulu-cmd/dalamanrenew` (salt okunur; push yok).
   - Önceki yazıların gövdelerine (`blog-src/body_*_en.html`) bakıp aynı yapı, ton ve HTML sınıflarıyla (`h2`, `h3`, `ul.check`, `div.box`) 900–1.300 kelimelik İngilizce gövde yaz; sonra TR ve RU çevirileri. İç linkler: EN `/blog/<slug>/`, TR `/tr/blog/<slug>/`, RU `/ru/blog/<slug>/`.
   - `posts_extra.py` sonuna yeni `POSTS.append(dict(...))` ekle (mevcut kayıtlarla aynı alanlar: crumb, by, title (<60 karakter), h1, desc (<155 karakter), alt, cap, wa, ctah, ctap, ctab, cdate, ch2, cp; tarih = yayın günü).
   - `build.py` içindeki üç dilin 'soon' metnini takvimdeki bir sonraki yazıya göre güncelle.
   - Kapak görseli: `blog/img/<kisa-ad>.webp`, 1600×900, <80 KB. Tercihen Blender sahnesinden kare (kullanıcının Mac'inde ~/Downloads/RenewMyVilla-reel*.blend; device_stage_files ile al, `pip install bpy --break-system-packages`, Cycles CPU 32 örnek, yatay kamera ekle). Olmazsa carousel stiliyle sade tipografik kapak (HTML + playwright).
   - `python3 _icerik/blog-src/build.py` (depo kökünde çalıştır; çıktıyı depo köküne yazar). Playwright ile yerelde test et: http.server, tüm iç linkler 200, JS hatası yok, 360 px'te yatay taşma yok.
3. Yayın (Claude in Chrome, kullanıcının Chrome'u, GitHub'a giriş yapılmış):
   - Değişen dosyaları bul: yerel git blob sha'larını `https://api.github.com/repos/kamertulu-cmd/dalamanrenew/git/trees/main?recursive=1` ile karşılaştır.
   - Her klasör için `https://github.com/kamertulu-cmd/dalamanrenew/upload/main/<klasör>` aç, `find` ile file input'u bul, `file_upload` ile dosyayı yükle (dosya cloud çalışma klasöründe olmalı, /tmp değil), commit mesajını JS ile yaz (input[placeholder="Add files via upload"], native value setter + input event), "Commit changes" düğmesine bas. Önce yeni yazı sayfaları ve görsel, sonra blog index'leri ve sitemap.xml.
   - `_icerik/blog-src/` altındaki güncellenen dosyaları (posts_extra.py, build.py, yeni body_*.html) ve `_icerik/takvim.json`'u da aynı yolla yükle, yoksa gelecek hafta kaybolur.
   - Doğrula: contents API sha'ları eşleşsin; 1–2 dk sonra canlı sayfalar 200 dönsün.
   - Search Console (kamertulu@gmail.com, mülk https://renewmyvilla.com/): URL denetimi çubuğuna EN yazı adresini yaz → "Dizine eklenmesini iste". Site Haritaları → sitemap.xml'i yeniden gönder.
4. Sosyal medya (Meta Business Suite composer: https://business.facebook.com/latest/composer/?asset_id=1610960045424737&business_id=1610965562090852):
   - Bu haftanın 3 paylaşımı, saat 22:00 (Türkiye), Instagram + Facebook birlikte:
     - Pazartesi: yeni blog yazısından 6 slaytlık carousel.
     - Çarşamba: önceki bir blog yazısından carousel veya tek görsellik "quick tip" (1080×1350).
     - Cuma: başka bir eski yazıdan carousel ya da sezon ipucu. Aynı içeriği 4 haftadan önce tekrarlama.
   - Carousel: `carousel/make.py <spec.json> <çıktı klasörü>` (önce carousel klasöründe `npm i @fontsource/manrope`). Spec yapısı için `carousel/c1.json`. Slayt 1 kapak (teal, büyük soru başlığı, görsel), 2–5 içerik, 6 CTA (WhatsApp + renewmyvilla.com/blog). make.py'nin "overflow check" çıktısı boş olmalı; slaytlara bakarak kontrol et.
   - Composer: sayfaya `HTMLInputElement.prototype.click` kancası ekle (file input'u yakala), "Add photo/video"ya tıkla, `find` ile file-input'u bul, `file_upload` ile slaytları sırayla yükle. Metni ClipboardEvent paste ile yaz (aria-label "Write in the dialogue box to include text with your post."). Açılan hashtag önerisini boş bir yere tıklayıp kapat. "Set date and time" anahtarını aç; tarih kutusuna tıklayıp takvimden günü seç (Facebook ve Instagram ayrı), saat alanına tıklayıp ArrowUp/ArrowDown ile 22:00 yap; zoom ile kontrol et. "Schedule" → açılan boost penceresinde "Maybe later".
   - Scheduled sekmesinde (posts/scheduled_posts) her paylaşımın iki platformda da listelendiğini doğrula.
   - Açıklama: kısa kanca cümlesi, 2–3 cümle değer, "Full guide on our blog: renewmyvilla.com/blog", WhatsApp, 8–10 etiket (#dalaman #gocek #fethiye #dalyan + konu + #renewmyvilla).
5. `takvim.json`'u güncelle (blog durumu "yayinda" + gerçek tarih; sosyal kayıtlar) ve yükle.
6. Geçici dosyaları sil. Kullanıcıya 4–6 satır Türkçe özet: yayınlanan yazı (link), planlanan 3 paylaşım (gün/konu), Search Console durumu, varsa sorun ve onun yapması gereken tek şey.

## Sorun olursa
- Chrome bağlı değilse / Mac uyuyorsa: hiçbir şeyi yarım bırakma; kullanıcıya "Mac'i aç, Chrome açık kalsın" de ve dur.
- GitHub/Meta/Google giriş isterse: şifre girme; kullanıcıya bildir ve dur.
- Bir adım iki denemede olmuyorsa geç, özetinde yaz.
