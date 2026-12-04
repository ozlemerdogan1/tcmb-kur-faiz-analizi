import os
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
KEY = os.getenv("EVDS_KEY")

def evds_veri_cek(seri, baslangic, bitis):
    url = (
        "https://evds3.tcmb.gov.tr/igmevdsms-dis/"
        f"series={seri}&startDate={baslangic}&endDate={bitis}&type=json"
    )
    cevap = requests.get(url, headers={"key": KEY}, timeout=30)
    cevap.raise_for_status()
    if "json" not in cevap.headers.get("Content-Type", ""):
        raise RuntimeError("JSON beklenirken şu geldi: " + cevap.text[:200])
    return pd.DataFrame(cevap.json()["items"])

if __name__ == "__main__":
    df = evds_veri_cek("TP.DK.USD.S", "01-01-2024", "31-12-2024")
    print(df.head())
    df.to_csv("data/usdtry.csv", index=False)


