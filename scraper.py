"""
Dizin sayfasını indirir ve her karttan çok-alanlı kayıt çıkarır.

Bir başka rehbere geçerken DEĞİŞTİRECEĞİN TEK YER: parse_directory().
Sayfa JavaScript ile yükleniyorsa requests yerine Playwright'a geçilir
(bkz. price-tracker projesindeki iki-motorlu yapı).
"""

import requests
from bs4 import BeautifulSoup

import config

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    )
}


def fetch(url):
    resp = requests.get(url, headers=HEADERS, timeout=config.TARGET["timeout"])
    resp.raise_for_status()
    resp.encoding = resp.apparent_encoding
    return resp.text


def _text(card, selector):
    el = card.select_one(selector)
    return el.get_text(strip=True) if el else ""


def parse_directory(html):
    """
    Her 'kart'tan bir kayıt çıkarır.
    >>> Gerçek rehbere geçerken sadece buradaki CSS seçicilerini değiştir. <<<
    İşletme rehberinde tipik alanlar: isim, kategori, telefon, adres, web sitesi.
    """
    soup = BeautifulSoup(html, "html.parser")
    records = []
    for card in soup.select("div.country"):
        name = _text(card, "h3.country-name")
        if not name:
            continue
        records.append(
            {
                "name": name,
                "capital": _text(card, "span.country-capital"),
                "population": _text(card, "span.country-population"),
                "area_km2": _text(card, "span.country-area"),
            }
        )
    return records
