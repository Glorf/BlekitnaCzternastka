# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Website of the scout troop "Błękitna XIV" (Polish-language, `lang="pl"`) and of its adventure race "Błękitny Grom" (`/grom/`), published on GitHub Pages at `blekitna14.org`. Pushing to `master` publishes the site. The old hand-written Bootstrap site was removed in December 2026 (see git history).

## Strona

Flask + Jinja2 + Frozen-Flask. Pięć podstron z `app.py`: Start `/`, Drużyny `/druzyny/`, Obóz `/oboz/`, Archiwum `/archiwum/`, Kontakt i FAQ `/kontakt/`, plus `/procent/` (1,5%). Treść do edycji (drużyny, kontakty, FAQ, archiwum, obozy, linki) jest w `data/site.yml` (uwaga: w YAML tekst z `: ` w środku trzeba ująć w cudzysłów, test to wyłapie); szablony w `templates/`, style, JS i zdjęcia w `static/`.

- Podgląd: `python app.py`. Testy: `python -m unittest discover tests`.
- Build: `python freeze.py` (do `build/`, z `CNAME` i przekierowaniami ze starych adresów, lista `PRZEKIEROWANIA`). Publikacja: workflow `.github/workflows/pages.yml` (push do `master`, co tydzień, ręcznie); źródło w ustawieniach Pages to „GitHub Actions”.
- Albumy Flickra: `FLICKR_API_KEY=... python flickr.py` zapisuje `data/flickr.json` (bez tego pliku strona pokazuje tylko link do Flickra, a galeria na Start wraca do statycznych zdjęć). Klucza nie wpisujemy do repo.
- Zarchiwizowane makiety A–E: `docs/makiety/`. Katalog `Logotypy/` (lokalne źródła logo, nie w repo); do strony trafiły tylko pliki z `static/img/logo/`.
- Dane w `site.yml` oznaczone „do uzupełnienia” oraz FAQ to na razie przykłady.

## Conventions

- File and directory names use kebab-case.
- Commit messages are short Polish descriptions.
- Files that are not committed (gitignored, e.g. `archiwum/files/`, `*.zip`) live in a shared Dropbox folder linked from README.md.
