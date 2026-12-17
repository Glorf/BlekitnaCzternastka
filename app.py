"""Strona Błękitnej XIV: Flask + Jinja2, zamrażana do statycznego HTML (freeze.py).

Cała treść do aktualizowania (drużyny, kontakty, obozy) jest w data/site.yml.
"""
import datetime
import random
import re
from pathlib import Path

import yaml
from flask import Flask, render_template, url_for
from markupsafe import Markup, escape

import flickr

ROOT = Path(__file__).parent

app = Flask(__name__)


def load_site():
    with open(ROOT / "data" / "site.yml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_grom():
    """Treść strony rajdu Błękitny Grom (data/grom.yml)."""
    with open(ROOT / "data" / "grom.yml", encoding="utf-8") as f:
        return yaml.safe_load(f)


@app.template_filter("tel")
def tel_filter(phone):
    """'600 100 200' -> 'tel:600100200'"""
    return "tel:" + re.sub(r"[^\d+]", "", phone)


# Cele odnośników w tekstach z site.yml, np. [Drużyny](druzyny): (trasa, kotwica).
LINKI_W_TEKSCIE = {"druzyny": ("druzyny", None), "oboz": ("oboz", None), "archiwum": ("archiwum", None),
                   "powody": ("start", "powody"), "kontakt": ("kontakt", "kontakt")}


@app.template_filter("odnosniki")
def odnosniki_filter(text):
    """Zamienia [napis](cel) na odnośnik do podstrony; reszta tekstu jest escapowana."""
    def link(m):
        trasa, kotwica = LINKI_W_TEKSCIE[m.group(2)]
        return f'<a href="{url_for(trasa, _anchor=kotwica)}">{m.group(1)}</a>'
    return Markup(re.sub(r"\[([^\]]+)\]\(([a-z]+)\)", link, str(escape(text))))


@app.context_processor
def inject_site():
    return {"site": load_site(), "noindex": app.config.get("NOINDEX", False)}


def _tile(a):
    """Minimalne dane albumu do wbudowania w stronę (dla galerii w JavaScript)."""
    return {"u": a["url"], "t": f'{a["tytul"]} ({a["zdjec"]} zdjęć)', "r": a["rok"], "n": a["nazwa"],
            "p": a.get("zdjecia") or ([a["okladka"]] if a["okladka"] else [])}


def gallery_albums(site, newest=2, rand=2):
    """Albumy do galerii na stronie głównej: najnowsze plus losowe.

    Zwraca (galeria, dane): galeria to wersja wylosowana przy budowaniu strony
    (dla przeglądarek bez JavaScriptu), dane to pula, z której static/js/gallery.js
    losuje od nowa przy każdym wejściu na stronę."""
    albums = flickr.load()
    if not albums:
        return [], None
    for a in albums:
        a["rok"] = flickr._year(a) or ""
        a["nazwa"] = re.sub(r"^\s*\d{4}(\s*[-–/]\s*|\s+)", "", a["tytul"]).strip()
    dated = [a for a in albums if a["rok"]]
    latest = sorted(dated, key=lambda a: (a["rok"], a["data"]), reverse=True)[:newest]
    taken = {a["id"] for a in latest}
    pool = {}
    for g in site["zdjecia"]:
        for a in flickr.filter_albums(albums, g.get("slowa"), g.get("wyklucz")):
            if a["id"] not in taken:
                pool[a["id"]] = a
    picked = random.sample(list(pool.values()), min(rand, len(pool)))
    chosen = [dict(a) for a in latest + picked]
    for a in chosen:
        a["twarz"] = random.choice(a["zdjecia"]) if a.get("zdjecia") else a["okladka"]
    data = {"newest": [_tile(a) for a in latest], "pool": [_tile(a) for a in pool.values()]}
    return chosen, data


@app.route("/")
def start():
    galeria, galeria_dane = gallery_albums(load_site())
    return render_template("start.html", page="start", galeria=galeria, galeria_dane=galeria_dane)


@app.route("/druzyny/")
def druzyny():
    return render_template("druzyny.html", page="druzyny")


@app.route("/oboz/")
def oboz():
    albums = flickr.load()
    site = load_site()
    for g in site["zdjecia"]:
        g["albumy"] = flickr.filter_albums(albums, g.get("slowa"), g.get("wyklucz"))
    return render_template("oboz.html", page="oboz", site=site)


@app.route("/kontakt/")
def kontakt():
    return render_template("kontakt.html", page="kontakt")


@app.route("/archiwum/")
def archiwum():
    return render_template("archiwum.html", page="archiwum")


@app.route("/procent/")
def procent():
    return render_template("procent.html", page="procent")


def _grom_page(page, **extra):
    """Wspólny kontekst podstron Gromu: dane z data/grom.yml i klucz aktywnej pozycji menu."""
    grom = load_grom()
    return render_template(f"grom/{page}.html", grom=grom, page=page, **extra)


def grom_galeria(grom):
    """Mała galeria Gromu na Starcie: zdjęcia z pierwszego albumu z data/flickr.json, który je ma."""
    albumy = {a["id"]: a for a in flickr.load()}
    wybrane = list(grom["galeria"].get("pliki") or [])  # nazwy plików z static/grom/img/galeria/
    for album_id in grom["galeria"]["albumy"]:
        a = albumy.get(str(album_id))
        if a and (wybrane or a.get("zdjecia")):
            # ręcznie wybrane pliki mają pierwszeństwo przed losową próbką z Flickra
            return {"album": a, "zdjecia": wybrane or a["zdjecia"][: grom["galeria"]["liczba"]]}
    return None


@app.route("/grom/")
def grom_start():
    grom = load_grom()
    dni = max(0, (grom["edycja"]["data"] - datetime.date.today()).days)
    return _grom_page("start", dni=dni, galeria=grom_galeria(grom))


@app.route("/grom/pierwszy-raz/")
def grom_pierwszy_raz():
    return _grom_page("pierwszy_raz")


@app.route("/grom/trasy/")
def grom_trasy():
    grom = load_grom()
    albumy = {a["id"]: a for a in flickr.load()}
    for e in grom["archiwum"]:
        e["album"] = albumy.get(str(e.get("flickr_id")))
    return render_template("grom/trasy.html", grom=grom, page="trasy")


@app.route("/grom/zapisy/")
def grom_zapisy():
    return _grom_page("zapisy")


@app.route("/grom/zawodnik/")
def grom_zawodnik():
    return _grom_page("zawodnik")


@app.route("/grom/wyniki/")
def grom_wyniki():
    return _grom_page("wyniki")




@app.route("/grom/o-nas/")
def grom_o_nas():
    return _grom_page("o_nas")


if __name__ == "__main__":
    app.run(debug=True)
