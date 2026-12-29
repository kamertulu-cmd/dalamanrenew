# RenewMyVilla haftalık içerik görevi

Bu klasör (`_icerik/`) GitHub Pages'te yayınlanmaz (alt çizgiyle başlayan klasörleri Jekyll atlar). Günlük zamanlanmış görev buradaki araçlarla çalışır.

## İşletme
- RenewMyVilla: Dalaman'da villa tadilat, onarım ve kış bakımı. Hedef kitle: yılın çoğunu İngiltere'de geçiren İngiliz villa sahipleri (Dalaman, Göcek, Fethiye, Dalyan).
- Site: https://renewmyvilla.com (GitHub Pages, depo kamertulu-cmd/dalamanrenew, dal main). Blog: /blog/ (EN), /tr/blog/, /ru/blog/.
- İletişim: WhatsApp +90 850 308 06 53, renewmyvilla@gmail.com. Instagram @renewmyvilla, Facebook sayfası "Renew My Villa".
- Meta Business Suite: asset_id=1610960045424737, business_id=1610965562090852.

## Kullanıcının onayladığı bilgiler (yazılarda kullanılabilir)
- Teklifler sterlin, euro veya lira olarak verilebilir (kullanıcı 25 Aralık 2026'da onayladı).
- Süreç: WhatsApp'tan fotoğraf/görüntülü görüşme → keşif → yazılı, kalem kalem İngilizce teklif → iş boyunca haftalık fotoğraf/video → görüntülü teslim.
- Kış bakımı: belirli aralıklarla villa kontrolü ve her ziyaretten sonra tarihli fotoğraf raporu.

## Kurallar (her zaman)
- Fiyat, müşteri yorumu, referans, tamamlanmış iş, sertifika, sigorta, garanti gibi kullanıcının söylemediği hiçbir iddia yazma. Rakam/tarih/kanun bilgisi yazacaksan önce web aramasıyla doğrula; doğrulayamadığını yazma.
- 3D/Blender görselleri "3D animation" / "Illustration" diye etiketle; gerçek iş fotoğrafı gibi sunma. AI ile üretilmiş gerçekçi görsel/video kullanılmaz (kullanıcı ayrıca onaylamadıkça).
- Reklam/boost yok, para harcama yok. "Boost" pencerelerinde "Maybe later".
- Yorumlara ve mesajlara cevap verme, DM açma; sadece raporla.
- Bekleyen kullanıcı kararlarına (takvim.json → bekleyen_kullanici_karari) dokunma.
- Kullanıcıya Türkçe yaz. Siteye/sosyal medyaya giden metinler İngilizce (blog ayrıca TR ve RU).

## Günlük akış (her sabah) — kullanıcı 24 Aralık 2026'da HER GÜN 1 blog yazısı + HER GÜN 1 paylaşım istedi
0. Bugünün tarihi Europe/Istanbul'a göre. Önce durumu kontrol et: bugün için blog yazısı zaten yayında mı (takvim.json'da bugünün tarihli "yayinda" kaydı ya da sitede bugünün tarihli yazı)? Bugün 22:00'ye zaten zamanlanmış bir paylaşım var mı (Meta Business Suite → Scheduled)? Olanı tekrar yapma.
1. Konu: `takvim.json` → `blog` listesinde `durum: "bekliyor"` olan İLK kaydı al (planli tarihlerine bakma; artık her gün bir tane). Liste bittiyse aşağıdaki "Yeni konu bulma" kurallarıyla yeni bir konu ekle.
   Yeni konu bulma: hedef kitlenin (İngiltere'de yaşayan villa sahipleri) Google'da arayacağı, mevcut yazılarla ÇAKIŞMAYAN (slug/başlık/hedef arama farklı), RenewMyVilla'nın hizmetlerine (tadilat, onarım, boya, su yalıtımı, havuz, bahçe, elektrik, tesisat, klima, kış bakımı, anahtar tutma/kontrol) bağlanan pratik bir konu. Search Console → Performans → Sorgular'daki gerçek aramalar varsa önce onları kullan. Kaydı takvim.json'a ekle.
2. Kalite çıtası (her gün yazılsa da düşmez): EN gövde 800–1.200 kelime, somut ve yerel (Muğla iklimi, kış yağmurları, yerel malzeme/uygulama), tekrar eden dolgu yok, aynı cümle kalıplarını yazılar arasında kopyalama. Her yazı ayrı bir aramaya hizmet etsin. Rakam/tarih/kanun bilgisini web aramasıyla doğrula, doğrulayamadığını yazma. Kullanıcının söylemediği fiyat/müşteri/iddia yok. Sonra TR ve RU çeviriler (doğal dil, makine çevirisi kokmasın).
3. Blog yazısı teknik adımlar:
   - `git clone --depth 1 https://github.com/kamertulu-cmd/dalamanrenew site` (salt okunur; push yok).
   - Önceki gövdelere (`_icerik/blog-src/body_*_en.html`) bakıp aynı HTML sınıflarıyla (`h2`, `h3`, `ul.check`, `div.box`) gövdeleri yaz: `_icerik/blog-src/body_<slug>_{en,tr,ru}.html`. İç linkler: EN `/blog/<slug>/`, TR `/tr/blog/<slug>/`, RU `/ru/blog/<slug>/`; her yazıda ilgili 1–2 eski yazıya link ver.
   - HER yazının gövdesi "Kısa cevaplar" bölümüyle biter (kullanıcı 25 Aralık 2026'da istedi): `<section class="faq">` içinde `<h2>Quick answers</h2>` (TR "Kısa cevaplar", RU "Короткие ответы"), ardından 3–4 kez `<h3>soru?</h3><p>cevap</p>`. Sorular insanların Google'a/yapay zekâya yazacağı gibi tam cümle (yer adı veya "in Turkey" içersin), cevap 2 cümle, net ve doğrudan, yalnızca yazıda geçen doğrulanmış bilgi. build.py bu bölümden FAQPage yapılandırılmış verisini kendisi üretir. Örnek: `body_dask-earthquake-insurance-foreign-owners_en.html` sonu.
   - `posts_extra.py` sonuna `POSTS.append(dict(...))` (alanlar: crumb, by, title <60 karakter, h1, desc <155 karakter, alt, cap, wa, ctah, ctap, ctab, cdate, ch2, cp; date = bugün).
   - `build.py` içindeki üç dilin 'soon' metni: "A new guide every day. Next: ..." / "Her gün yeni bir rehber. Sıradaki: ..." / "Новая статья каждый день. Следующая: ..." ve takvimdeki bir sonraki konu.
   - Kapak: `blog/img/<kisa-ad>.webp`, 1600×900, <80 KB, her yazıya farklı. Tercih: Blender sahnesinden farklı açıyla kare (kullanıcının Mac'inde ~/Downloads/RenewMyVilla-reel*.blend; device_stage_files ile al; `pip install bpy --break-system-packages`; yeni bir yatay kamera ekle; Cycles CPU 32 örnek). Olmazsa carousel stiliyle tipografik kapak (HTML + playwright). Altyazıda "Illustration" yaz.
   - Depo kökünde `python3 _icerik/blog-src/build.py`. Playwright ile yerelde test: http.server, tüm iç linkler 200, JS hatası yok, 360 px'te yatay taşma yok.
4. Yayın (Claude in Chrome, kullanıcının Chrome'u, GitHub'a giriş yapılmış):
   - Değişen dosyaları bul: yerel git blob sha'larını `https://api.github.com/repos/kamertulu-cmd/dalamanrenew/git/trees/main?recursive=1` ile karşılaştır (önbellek yanıltabilir; doğrulamada son commit sha'sıyla contents API kullan).
   - Her klasör için `https://github.com/kamertulu-cmd/dalamanrenew/upload/main/<klasör>` aç, `find` ile file input'u bul, `file_upload` ile yükle (dosya cloud çalışma klasöründe olmalı, /tmp değil). "Uploading N of N files" yazısı kaybolana kadar bekle, sonra commit mesajını JS ile yaz (input[placeholder="Add files via upload"], native value setter + input event) ve "Commit changes"e bas. Sıra: yeni yazı sayfaları + görsel, sonra blog index'leri + sitemap.xml, en son `_icerik/` (blog-src değişiklikleri ve takvim.json).
   - Doğrula: son commit'teki contents API sha'ları eşleşsin; 1–2 dk sonra canlı sayfalar 200.
   - Search Console (kamertulu@gmail.com, https://renewmyvilla.com/): üstteki URL denetimi çubuğuna EN yazı adresini yaz → Enter → "Dizine eklenmesini iste" (günlük kota dolarsa geç, özetinde yaz). Site Haritaları → sitemap.xml'i yeniden gönder.
5. Paylaşım (her gün 1 tane, 22:00 Türkiye, Instagram + Facebook birlikte): o günün yazısından 6 slaytlık carousel.
   - `_icerik/carousel/make.py <spec.json> <çıktı>` (carousel klasöründe önce `npm i @fontsource/manrope`). Spec için `carousel/c1.json` örneği; görsel yolu spec dosyasına göre göreli. Slayt 1 kapak (teal, büyük soru başlığı, kapak görseli), 2–5 içerik, 6 CTA (WhatsApp + renewmyvilla.com/blog). "overflow check" çıktısı boş olmalı; slaytlara bakarak kontrol et.
   - Composer: https://business.facebook.com/latest/composer/?asset_id=1610960045424737&business_id=1610965562090852. Sayfaya `HTMLInputElement.prototype.click` kancası ekle, "Add photo/video"ya tıkla, `find` ile file-input'u bul, `file_upload` ile slaytları sırayla yükle. Metni ClipboardEvent paste ile yaz (aria-label "Write in the dialogue box to include text with your post."). Hashtag önerisini boş yere tıklayıp kapat. "Set date and time"ı aç; tarih kutusuna tıklayıp takvimden günü seç (Facebook ve Instagram ayrı ayrı), saat alanında ArrowUp/ArrowDown ile 22:00; zoom ile kontrol. "Schedule" → boost penceresinde "Maybe later".
   - Scheduled sekmesinde iki platformda da göründüğünü doğrula.
   - Açıklama: kanca cümlesi, 2–3 cümle değer, "Full guide on our blog: renewmyvilla.com/blog", WhatsApp +90 850 308 06 53, 8–10 etiket (#dalaman #gocek #fethiye #dalyan + konu + #renewmyvilla).
   - O gün için zaten zamanlanmış bir paylaşım varsa yenisini ekleme; carousel'i bir sonraki boş güne zamanla.
6. `takvim.json`'u güncelle (blog: durum "yayinda", tarih = bugün; sosyal: tarih/konu/durum "planlandi") ve `_icerik/` değişiklikleriyle yükle.
7. Geçici dosyaları sil, açtığın sekmeleri kapat. Kullanıcıya 3–5 satır Türkçe özet: yazının linki, zamanlanan paylaşım, Search Console durumu, varsa sorun ve yapması gereken tek şey. Pazartesileri ek olarak son 7 günün izlenme/takipçi özeti (posts/published_posts).

## Aylık uzun soru kontrolü (her ayın 1'inde, günlük akıştan önce)
Search Console → Performans → son 3 ay → Sorgular → "+ Filtre ekle" / "Yeni" → Sorgu → "Özel (normal ifade)" → `^(\S+\s+){7,}\S+$` (8 kelime ve üzeri sorgular). Gösterime göre sırala. Çok gösterim alıp az tıklanan her soru için: ilgili yazının "Kısa cevaplar" bölümüne o soruyu `<h3>` olarak ve altına 2 cümlelik net cevabı ekle (3 dilde), yoksa takvim.json'a yeni konu olarak ekle; build et, yayınla, Search Console'da o sayfa için dizine eklenmesini iste. "Veri yok" ise (site yeniyken normal) bunu özette tek satırla yaz ve geç. Bulunan soruları takvim.json'daki `uzun_sorular` listesine (tarih, soru, gösterim, tıklama, eklendiği sayfa) kaydet.

## Sorun olursa
- Chrome bağlı değilse / Mac uyuyorsa: hiçbir şeyi yarım bırakma; kullanıcıya "Mac'i aç, Chrome açık kalsın" de ve dur.
- GitHub/Meta/Google giriş isterse: şifre girme; kullanıcıya bildir ve dur.
- Bir adım iki denemede olmuyorsa geç, özetinde yaz.
- Meta "0 links remaining" / "Delete your link to finish posting" derse (aylık Facebook link kotası doldu; 29 Aralık 2026'da 8/8 kullanılmıştı, 1'inde sıfırlanır): açıklamada adres yerine "Full guide on our blog: link in our profile." yaz, Schedule'ın üstüne gelip açılan pencerede "Delete link"e bas (sadece taslaktaki link önizlemesini siler), sonra zamanla. Adres 6. slaytta zaten yazılı.
