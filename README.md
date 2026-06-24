# Lead Scraper — Directory to Structured Lead List

A directory scraper that extracts multi-field records from listing pages and exports
them as a clean **CSV** and a formatted **Excel** lead list. Built to demonstrate
structured, multi-field extraction (name + several attributes per record) with
de-duplication and ready-to-share output.

The demo target is a public practice directory; the same structure applies to a
business directory, where each record would carry fields like name, category, phone,
address, and website.

## What it does

- Scrapes every card on a directory page into a structured record
- Extracts multiple fields per record (not just one value)
- Removes duplicate records
- Exports to both `leads.csv` and a formatted `leads.xlsx`

## Usage

```bash
pip install -r requirements.txt
python main.py
```

Output is written to `data/leads.csv` and `data/leads.xlsx`.

## Adapting to another directory

1. Set `TARGET['url']` and the output columns (`FIELDS`) in `config.py`
2. Update the CSS selectors in `scraper.py → parse_directory()`

Everything else (de-duplication, CSV, Excel) stays the same.

**JavaScript-rendered directories:** if the listings load after the page (via
JavaScript), swap `requests` for Playwright in `scraper.fetch()` — see the two-engine
approach in my [price-tracker](https://github.com/ussatilmis/price-tracker) project.

## Notes

- The default target is a sandbox built for scraping practice.
- For real directories, scrape only public business information, and always review the
  site's Terms of Service and `robots.txt` before running in production.
