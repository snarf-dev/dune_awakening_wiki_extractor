# Dune Awakening Wiki Extractor

A Python tool to scrape and extract unique schematics from the [Dune Awakening Wiki](https://awakening.wiki).

The script fetches all pages in the **Schematics** category, parses their infobox data, and exports a CSV containing key details like:

- Title
- Image URL
- Page URL
- Owned (placeholder column for tracking)
- Notes (placeholder column for tracking)

This CSV can then be consumed by the static web tracker UI hosted on GitHub Pages [https://github.com/snarf-dev/dune_awakening_schematics_tracker](https://github.com/snarf-dev/dune_awakening_schematics_tracker).

## Usage

1. Clone the repository and enter the project directory:

```bash
git clone git@github.com:snarf-dev/dune_awakening_wiki_extractor.git
cd dune_awakening_wiki_extractor
```

2. Create a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate   # On Windows use: .venv\\Scripts\\activate
pip install -r requirements.txt
```

3. Run the extractor:

```bash
python main.py
```

This will generate or update `dune_unique_schematics.csv`.

Typical dependencies used by this project include:

- `requests`
- `beautifulsoup4`
- `pandas`

## Development Notes

- The script currently uses BeautifulSoup for HTML parsing of the infobox data.
- Adjust the parsing logic in `main.py` if the wiki structure changes.
- The CSV schema is intentionally simple so it can feed into the tracker web app.

## License

None - Feel free to do whatever you like with this code.