"""Buduje statyczną stronę do build/ (publikowaną pod blekitna14.org/).

python freeze.py
"""
import shutil
from pathlib import Path

from flask_frozen import Freezer

from app import app

ROOT = Path(__file__).parent
OUT = ROOT / "build"
EXTRA = ["CNAME", ".nojekyll", "favicon.ico"]

# Adresy starej strony i wersji demo -> nowe podstrony, żeby dawne linki nie kończyły się błędem 404.
PRZEKIEROWANIA = {
    "o-nas/": "/druzyny/",
    "dolacz-do-nas/": "/kontakt/",
    "jeden-procent/": "/procent/",
    "zimo/": "/oboz/",
    "historia/": "/archiwum/",
    "100-lecie/": "/archiwum/",
    "aktualnosci.html": "/",
    "grom/info/": "/grom/trasy/",
    "grom/onas/": "/grom/o-nas/",
    "grom/orajdzie/": "/grom/pierwszy-raz/",
    "grom/przedgrom/": "/grom/",
    "grom/zgloszenia/": "/grom/zapisy/",
    "demo/": "/",
    "demo/grom/": "/grom/",
}

app.config["FREEZER_DESTINATION"] = str(OUT)
app.config["FREEZER_REMOVE_EXTRA_FILES"] = True


def przekierowanie(cel):
    return (f'<!doctype html>\n<html lang="pl">\n<meta charset="utf-8">\n'
            f'<meta http-equiv="refresh" content="0; url={cel}">\n'
            f'<link rel="canonical" href="https://blekitna14.org{cel}">\n'
            f'<title>Strona przeniesiona</title>\n'
            f'<p>Ta strona ma nowy adres: <a href="{cel}">blekitna14.org{cel}</a></p>\n')


def main():
    Freezer(app).freeze()
    for stary, cel in PRZEKIEROWANIA.items():
        plik = OUT / (stary + "index.html" if stary.endswith("/") else stary)
        plik.parent.mkdir(parents=True, exist_ok=True)
        plik.write_text(przekierowanie(cel), encoding="utf-8")
    for name in EXTRA:
        if (ROOT / name).exists():
            shutil.copy(ROOT / name, OUT / name)
    print(f"Gotowe: {OUT.name}/")


if __name__ == "__main__":
    main()
