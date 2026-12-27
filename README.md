# Strona BŁ XIV

Strona szczepu (blekitna14.org) i rajdu Błękitny Grom (blekitna14.org/grom/). Flask + Frozen-Flask.

```
pip install -r requirements.txt
python app.py                  # podgląd na http://127.0.0.1:5000
python freeze.py               # statyczna strona do build/
python -m unittest discover tests
```

- **Treści:** `data/site.yml` (drużyny, drużynowi, kontakty, FAQ, archiwum, obozy, 1,5%). Szablony w `templates/`, style, skrypty i zdjęcia w `static/`.
- **Albumy z Flickra** (strona Obóz i galeria na głównej): `FLICKR_API_KEY=... python flickr.py` zapisuje `data/flickr.json`. Klucz jest tylko na Twoim komputerze, w pliku lądują wyłącznie publiczne dane o albumach.
- **Teksty do uzupełniania przez szczep:** współdzielony dokument (zob. wątek w historii zmian); po uzupełnieniu przepisujemy je do `data/site.yml`.
- Dane oznaczone w `site.yml` jako „do uzupełnienia” (terminy i ceny obozów, imię szczepowego, godziny zbiórek, FAQ) są przykładami.
- **Grom:** treść w `data/grom.yml`, szablony w `templates/grom/`, pliki w `static/grom/`.
- Zarchiwizowane makiety: `docs/makiety/`. Ustalenia z szczepowym: `docs/propozycja.md`.

## Publikacja

Workflow `.github/workflows/pages.yml` uruchamia testy, buduje stronę (`python freeze.py`) i publikuje `build/` na GitHub Pages: przy każdym pushu do `master`, co poniedziałek rano i na żądanie (Actions → Publikacja strony → Run workflow). W ustawieniach Pages źródłem jest „GitHub Actions”.

Żeby albumy z Flickra odświeżały się same, w repozytorium potrzebny jest sekret `FLICKR_API_KEY`. Bez niego używany jest `data/flickr.json`.

Adresy starej strony przekierowują na nowe (lista `PRZEKIEROWANIA` w `freeze.py`).

## Konwencje

- [wszystkie pliki (łącznie z tymi z .gitignore)](https://www.dropbox.com/sh/o7kwo1bq0cc7mqs/AACFT5Hs7CRNJkGPTB9off_Sa?dl=0)
- używamy-kebab-case
- krótkie opisy commitów po polsku
