"""
Tüm ayarlar burada. Başka bir dizine/rehbere geçerken:
  1) TARGET['url'] ve FIELDS'i güncelle
  2) scraper.py içindeki parse_directory() seçicilerini güncelle
Gerisi (dedup, CSV, Excel) aynı kalır.
"""

TARGET = {
    "name": "country_directory",
    # Demo: scraping pratiği için kurulmuş, izinli bir site (kayıt kartları içerir).
    # Gerçek bir işletme rehberine geçince sadece bu URL'yi + parser'ı değiştir.
    "url": "https://www.scrapethissite.com/pages/simple/",
    "request_delay": 1.0,
    "timeout": 20,
}

# Çıktıdaki sütun sırası ve başlıkları (anahtar = parse_directory'nin döndürdüğü alan).
FIELDS = [
    ("name", "Name"),
    ("capital", "Capital"),
    ("population", "Population"),
    ("area_km2", "Area (km2)"),
]

DATA_DIR = "data"
OUT_CSV = "data/leads.csv"
OUT_XLSX = "data/leads.xlsx"
