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
- Kur hareketlerinin nedenleri (faiz kararları, rezerv politikası vb.) bu aşamada incelenmedi. Sonraki adım politika faizi verisini ekleyerek kurla ilişkisine bakmak.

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