import time

import pandas as pd
import requests
from bs4 import BeautifulSoup

# Sayfa adresi iki klasörden birinde olabiliyor, sırayla denenir
TABANLAR = [
    "https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/PPK/PPK+Toplanti+Kararlari/",
    "https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/Main+Menu/Duyurular/Basin/2024/",
]

# (toplantı tarihi, TCMB duyuru kodu, karar, karar sonrası politika faizi %)
KARARLAR = [
    ("2024-01-25", "DUY2024-01", "artış", 45.0),
    ("2024-02-22", "DUY2024-09", "sabit", 45.0),
    ("2024-03-21", "DUY2024-14", "artış", 50.0),
    ("2024-04-25", "DUY2024-22", "sabit", 50.0),
    ("2024-05-23", "DUY2024-28", "sabit", 50.0),
    ("2024-06-27", "DUY2024-33", "sabit", 50.0),
    ("2024-07-23", "DUY2024-39", "sabit", 50.0),
    ("2024-08-20", "DUY2024-45", "sabit", 50.0),
    ("2024-09-19", "DUY2024-51", "sabit", 50.0),
    ("2024-10-17", "DUY2024-56", "sabit", 50.0),
    ("2024-11-21", "DUY2024-61", "sabit", 50.0),
    ("2024-12-26", "DUY2024-70", "indirim", 47.5),
]


def metin_cek(kod):
    for taban in TABANLAR:
        url = taban + kod
        cevap = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
        if cevap.status_code == 200:
            break
    else:
        raise RuntimeError("Sayfa bulunamadı: " + kod)
    sayfa = BeautifulSoup(cevap.text, "html.parser")
    metin = sayfa.get_text("\n", strip=True)
    bas = metin.find("Toplantıya Katılan Kurul Üyeleri")
    son = metin.find("Para Politikası Kurulu Toplantı Özeti beş iş günü")
    if bas != -1 and son != -1 and son > bas:
        metin = metin[bas:son]
    return url, metin


if __name__ == "__main__":
    satirlar = []
    for tarih, kod, karar, faiz in KARARLAR:
        try:
            url, metin = metin_cek(kod)
        except Exception as hata:
            print("HATA:", tarih, kod, hata)
            continue
        satirlar.append(
            {
                "Tarih": tarih,
                "kod": kod,
                "karar": karar,
                "politika_faizi": faiz,
                "url": url,
                "metin": metin,
            }
        )
        print(tarih, kod, len(metin), "karakter")
        time.sleep(1)

    df = pd.DataFrame(satirlar)
    df.to_csv("data/ppk_metinleri.csv", index=False)
    print("Kaydedildi:", df.shape)
    