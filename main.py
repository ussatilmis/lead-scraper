"""
Çalıştırmak için:  python main.py
Akış: dizin sayfasını indir -> kayıtları çıkar -> kopyaları at -> CSV + Excel yaz.
"""

import config
import exporter
import scraper


def run():
    print(f"Hedef: {config.TARGET['name']}")

    print("1/3  Sayfa indiriliyor ve ayrıştırılıyor...")
    html = scraper.fetch(config.TARGET["url"])
    records = scraper.parse_directory(html)
    print(f"      {len(records)} kayıt bulundu.")

    if not records:
        print("      Kayıt yok — parse_directory seçicilerini kontrol et (sayfa yapısı değişmiş olabilir).")
        return

    # Kopyaları at (aynı isimli kayıtları teke indir)
    seen, unique = set(), []
    for r in records:
        if r["name"] not in seen:
            seen.add(r["name"])
            unique.append(r)
    print(f"2/3  {len(records) - len(unique)} kopya temizlendi -> {len(unique)} benzersiz kayıt.")

    print("3/3  CSV + Excel yazılıyor...")
    csv_path, xlsx_path = exporter.export(unique)
    print(f"      {csv_path}")
    print(f"      {xlsx_path}")
    print("Bitti.")


if __name__ == "__main__":
    run()
