# TCMB EVDS ile USD/TRY Analizi

2024 yılı dolar/TL kurunu TCMB'nin EVDS sisteminden çekip günlük getiri ve oynaklık açısından inceleyen bir veri analizi projesi.

## Amaç

Bu projeyi, finansal veriyi API üzerinden çekmeyi, temizlemeyi ve temel bir risk göstergesiyle (oynaklık) analiz etmeyi öğrenmek için yaptım. İktisat eğitimimdeki kavramları (kur, getiri, oynaklık) Python ve pandas ile uygulamaya dönüştürmeyi hedefledim.

## Veri

- Kaynak: TCMB EVDS (evds3.tcmb.gov.tr)
- Seri: TP.DK.USD.S (dolar döviz satış kuru)
- Dönem: 01.01.2024 - 31.12.2024 (250 iş günü)

## Yöntem

1. EVDS API'sinden günlük kur verisi çekildi (`src/veri_cek.py`). API anahtarı `.env` dosyasında tutulur ve GitHub'a yüklenmez.
2. Tarih sütunu gerçek tarih tipine çevrildi, gereksiz sütun çıkarıldı.
3. 366 günün 116'sında kur verisi boş çıktı. İncelendiğinde 104'ünün hafta sonu, 12'sinin resmî tatil olduğu görüldü, bu günler analizden çıkarıldı.
4. Günlük getiri (bir önceki iş gününe göre yüzde değişim) hesaplandı.
5. Getirilerin standart sapması günlük oynaklık olarak alındı ve yıllığa çevrildi.
6. Bayram ve hafta sonu sonrası getirilerin sonucu bozup bozmadığı ayrıca test edildi.

## Bulgular

- 2024'te USD/TRY yaklaşık 29,5'ten 35,3'e yükseldi, yani yaklaşık %20 arttı.
- Günlük ortalama artış %0,07, günlük standart sapma %0,22 oldu.
- Günlük oynaklık yıllığa çevrildiğinde yaklaşık %3,5 eder. Bu, kurun sert dalgalanmalar yerine yavaş ve istikrarlı bir yükselişle ilerlediğini gösterir.
- En büyük tek günlük artış %1 ile 16 Nisan'da görüldü.
- Mart ayındaki belirgin yükseliş tek bir günde değil, birçok küçük artışla gerçekleşti.
- Art arda iki iş günü arasındaki getiriler ayrı hesaplandığında standart sapma %0,223'ten %0,219'a düştü, yani tatil etkisi sonucu önemli ölçüde değiştirmedi.

## Sınırlamalar

- Hafta sonu ve tatil sonrası getiriler birden fazla günü kapsıyor. Bu, o günlerin getirisini olduğundan büyük gösterebilir.
- Analiz yalnızca 2024 yılını kapsıyor, bu nedenle sonuçlar başka dönemlere genellenemez.
- Kur hareketlerinin nedenleri (rezerv politikası, dış şoklar vb.) bu analizde incelenmedi. Faiz ilişkisine notebooks/02_kur_faiz.ipynb dosyasında bakıldı.  

- Kur hareketlerinin nedenleri (rezerv politikası, dış şoklar vb.) bu analizde incelenmedi. Faiz ilişkisine notebooks/02_kur_faiz.ipynb, PPK metinlerine ise notebooks/03_ppk_metin.ipynb dosyasında bakıldı. Sonraki adım: metin puanlamasını bir dil modeli ile tekrarlı ve otomatik yapmak, tutarlılığını ölçmek.


## Nasıl çalıştırılır?

1. Depoyu indir ve sanal ortam kur:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. EVDS'den ücretsiz API anahtarı al (evds3.tcmb.gov.tr) ve proje klasörüne `.env` dosyası oluşturup içine yaz:
   ```
   EVDS_KEY=anahtarin
   ```
3. Veriyi indir:
   ```bash
   python src/veri_cek.py
   ```
4. `notebooks/01_kesif.ipynb` dosyasını aç ve hücreleri çalıştır.


## Kur ve faiz analizi (notebooks/02_kur_faiz.ipynb)

Soru: Fonlama faizi ile USD/TRY kuru birlikte mi hareket ediyor, faiz kararları kuru etkiliyor mu?

Veri: TCMB EVDS, 2024. USD/TRY döviz satış kuru ve TCMB ağırlıklı ortalama fonlama maliyeti (günlük). Fonlama maliyeti politika faizinin kendisi değildir.

Bulgular:
- Seviyeler arasındaki korelasyon 0,73. Ocak-Mart döneminde 0,86, Nisan-Aralık döneminde -0,28. Bu ilişki yıl boyunca sabit değil.
- Günlük kur getirisi ile günlük faiz değişimi arasındaki korelasyon 0,01, yani yok denecek kadar küçük. Bir gün gecikmeli bakınca da aynı (0,01).
- Faiz yılın 81 gününde değişti. 21 günde 1 puandan büyük hareket etti. Bu günlerde ortalama kur getirisi %0,035, diğer günlerde %0,076. Fark rastlantı sınırları içinde.
- 2024'teki 12 PPK gününde ortalama kur getirisi %0,006, diğer günlerde %0,076. PPK günü ve ertesi günde kurun yönü tutarlı değil.
- 21 Mart 2024 sürpriz faiz artışından (%45 → %50) sonraki gün fonlama maliyeti 2,20 puan arttı.

Sınırlamalar:
- Korelasyon nedensellik değildir. Faiz, kur baskısına tepki olarak da artmış olabilir.
- Sadece 12 PPK günü var, sonuçlar istatistiksel olarak zayıf.
- Faiz serisi politika faizi değil, ortalama fonlama maliyeti. PPK kararının etkisi bir gün gecikmeli görünebiliyor.
- Mayıs ve Haziran'daki sıçramaların nedeni veriyle doğrulanmadı.

## PPK karar metinlerinin analizi (notebooks/03_ppk_metin.ipynb)

2024'teki 12 PPK karar metni TCMB sitesinden indirildi (`src/ppk_metin_cek.py`). Her metne dilin sertliğini ölçen bir ton puanı verildi (-2 çok gevşek, +2 çok sert). Puan sadece metnin diline bakar, faiz kararı ayrı tutuldu. Ton puanı, toplantı günü ve ertesi gün USD/TRY getirisi ile ertesi günkü fonlama faizi değişimi ile karşılaştırıldı.

**Bulgular**
- Ton ile USD/TRY günlük getirisi arasında anlamlı bir ilişki görülmedi (korelasyon -0,27 ile 0,07 arası).
- Ton ile ertesi gün fonlama faizi değişimi aynı yönde hareket etti (korelasyon 0,78). Mart hariç 0,65, sadece faizin sabit kaldığı 9 toplantıda 0,54 çıktı.
- Kelime sayma yöntemi ile benim okumam arasındaki korelasyon 0,57. İki yöntem aynı yöne bakıyor ama aynı şeyi ölçmüyor.

**Sınırlamalar**
- Sadece 12 gözlem var. Sonuçlar bir ipucu olarak okunmalı, kanıt değil.
- Ton puanları tek bir kişi (yapay zekâ destekli okuma) tarafından verildi. Başka bir okuyucu ±1 farklı puan verebilir.
- Fonlama faizi politika faizi değildir. Mayıs ve Haziran'daki sıçramalar faiz sabitken oldu ve nedenleri doğrulanmadı.
- Korelasyon nedensellik anlamına gelmez.