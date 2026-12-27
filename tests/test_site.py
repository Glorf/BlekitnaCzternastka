"""Testy strony: python -m unittest discover tests"""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app import app, load_grom, load_site  # noqa: E402
from freeze import PRZEKIEROWANIA  # noqa: E402

PAGES = ["/", "/druzyny/", "/oboz/", "/archiwum/", "/kontakt/", "/procent/", "/grom/", "/grom/trasy/", "/grom/pierwszy-raz/", "/grom/zapisy/",
         "/grom/zawodnik/", "/grom/wyniki/", "/grom/o-nas/"]


class RedirectTests(unittest.TestCase):
    """Przekierowania ze starych adresów (freeze.py) muszą prowadzić do istniejących podstron."""

    def test_targets_exist_and_do_not_shadow_pages(self):
        for stary, cel in PRZEKIEROWANIA.items():
            self.assertIn(cel, PAGES, stary)
            self.assertNotIn("/" + stary, PAGES, "przekierowanie nadpisałoby podstronę")


class DataTests(unittest.TestCase):
    """Błędy w data/site.yml (np. dwukropek w tekście zamienia go w słownik) wychodzą tu, a nie na stronie."""

    def setUp(self):
        self.site = load_site()

    def test_texts_are_strings(self):
        for p in self.site["szczep"]["kim"] + self.site["archiwum"]["wstep"]:
            self.assertIsInstance(p, str)
        for q in self.site["faq"]:
            self.assertIsInstance(q["pytanie"], str)
            self.assertIsInstance(q["odpowiedz"], str)
        for d in self.site["druzyny"] + self.site["instruktorzy"]:
            for p in d["tekst"]:
                self.assertIsInstance(p, str, d["id"])

    def test_teams_have_contact_and_files(self):
        ids = [d["id"] for d in self.site["druzyny"] + self.site["instruktorzy"]]
        self.assertEqual(len(ids), len(set(ids)), "powtórzone id drużyny")
        for d in self.site["druzyny"]:
            self.assertTrue(d["druzynowy"]["telefon"], d["id"])
            self.assertTrue(d["druzynowy"]["email"], d["id"])
            self.assertLess(d["kol"], len(self.site["grupy"]), d["id"])
        for d in self.site["druzyny"] + self.site["instruktorzy"]:
            self.assertTrue((ROOT / "static/img" / d["zdjecie"]).exists(), d["id"])
            if d.get("logo"):
                self.assertTrue((ROOT / "static/img/logo" / d["logo"]).exists(), d["id"])

    def test_archive_links(self):
        for k in self.site["archiwum"]["zbiory"]:
            for l in k["linki"]:
                self.assertTrue(l["url"].startswith("http"), l["tytul"])


class PageTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_pages_render(self):
        for path in PAGES:
            r = self.client.get(path)
            self.assertEqual(r.status_code, 200, path)
            self.assertIn("<title>", r.get_data(as_text=True), path)

    def test_internal_links_resolve(self):
        for path in PAGES:
            html = self.client.get(path).get_data(as_text=True)
            for url in re.findall(r'(?:href|src)="(/[^"#?]*)', html):
                self.assertEqual(self.client.get(url).status_code, 200, f"{path} -> {url}")

    def test_teams_page_has_all_teams_and_tel_links(self):
        html = self.client.get("/druzyny/").get_data(as_text=True)
        site = load_site()
        for d in site["druzyny"] + site["instruktorzy"]:
            self.assertIn(f'id="{d["id"]}"', html)
        for d in site["druzyny"]:
            tel = "tel:" + re.sub(r"[^\d+]", "", d["druzynowy"]["telefon"])
            self.assertIn(f'href="{tel}"', html, d["id"])

    def test_kluszyn_not_in_homepage_hexes(self):
        self.assertNotIn("Kłuszyn", self.client.get("/").get_data(as_text=True))

    def test_menu(self):
        html = self.client.get("/oboz/").get_data(as_text=True)
        nav = re.search(r"<nav>(.*?)</nav>", html, re.S).group(1)
        for label in ["Drużyny", "Obóz", "Archiwum", "Kontakt", "Przekaż"]:
            self.assertIn(label, nav)
        self.assertNotIn(">Start<", nav)

    def test_faq_and_procent(self):
        self.assertIn("Najczęstsze pytania", self.client.get("/kontakt/").get_data(as_text=True))
        html = self.client.get("/procent/").get_data(as_text=True)
        self.assertIn(load_site()["procent"]["krs"], html)


GROM_PAGES = ["/grom/", "/grom/trasy/", "/grom/pierwszy-raz/", "/grom/zapisy/", "/grom/zawodnik/", "/grom/wyniki/", "/grom/o-nas/"]


class GromTests(unittest.TestCase):
    """Strona rajdu /grom/ i jej podstrony oraz dane (data/grom.yml)."""

    def setUp(self):
        self.grom = load_grom()
        self.client = app.test_client()

    def html(self, path):
        return self.client.get(path).get_data(as_text=True)

    def test_texts_are_strings(self):
        g = self.grom
        for t in [g["wstep"], g["ekipa"], g["edycja"]["tytul"], g["edycja"]["nazwa"], g["trasy_dodatkowo"],
                  g["zawodnik"]["miejsce_opis"], g["zawodnik"]["nocleg"]]:
            self.assertIsInstance(t, str)
        for d in g["dyscypliny"]:
            self.assertIsInstance(d["opis"], str, d["nazwa"])
        for t in g["trasy"]:
            for k in ("limit", "wiek", "zadania"):
                self.assertIsInstance(t[k], str, t["nazwa"])
            self.assertIsInstance(t["km"], (int, float), t["nazwa"])
            self.assertEqual(sum(t["km_etapow"].values()), t["km"], f'{t["nazwa"]}: długości etapów powinny dawać razem km trasy')
            self.assertTrue(all(isinstance(x, str) for x in t["etapy"]), t["nazwa"])
        for k in g["klasyfikacje"]:
            self.assertIsInstance(k["opis"], str, k["nazwa"])
        for q in g["faq"]:
            self.assertIsInstance(q["pytanie"], str)
            self.assertIsInstance(q["odpowiedz"], str, q["pytanie"])
            self.assertIsInstance(q["krotko"], str, q["pytanie"])
        pr = g["pierwszy_raz"]
        for k in ("czym", "etapy", "kto", "wybor", "przygotowanie"):
            self.assertIsInstance(pr[k]["tytul"], str, k)
        for lst in (pr["czym"]["punkty"], pr["przygotowanie"]["punkty"]):
            for x in lst:
                self.assertTrue(isinstance(x["tytul"], str) and isinstance(x["opis"], str), x)
        self.assertTrue(all(isinstance(x, str) for x in pr["kto"]["tekst"] + pr["etapy"]["przyklady"]))
        # przecinek w tekście wewnątrz {…} ucina wartość: opisy muszą kończyć się kropką
        for x in pr["czym"]["punkty"] + pr["przygotowanie"]["punkty"]:
            self.assertTrue(x["opis"].endswith("."), f'ucięty opis: {x["opis"]}')
        for o in pr["wybor"]["opcje"]:
            self.assertTrue(o["podpis"].endswith("."), f'ucięty podpis: {o["podpis"]}')
        self.assertTrue(all(isinstance(str(f["duze"]), str) and isinstance(f["opis"], str) for f in pr["kto"]["fakty"]))
        self.assertTrue({o["trasa"] for o in pr["wybor"]["opcje"]} <= {t["nazwa"] for t in g["trasy"]})
        for d in g["zawodnik"]["dzien"]:
            self.assertIsInstance(d["co"], str)
        for lst in (g["zapisy"]["kto"], g["zapisy"]["zasady"], g["zapisy"]["w_wpisowym"], g["zapisy"]["rezygnacja"],
                    g["o_nas"]["opis"], g["zawodnik"]["warunki"], g["zawodnik"]["pakowanie"]):
            self.assertTrue(all(isinstance(x, str) for x in lst), lst)

    def test_price_table_matches_deadlines(self):
        z = self.grom["zapisy"]
        for r in z["cennik"]:
            self.assertEqual(len(r["ceny"]), len(z["progi"]), r)
        dni = [p["do"] for p in z["progi"] if p.get("do")]
        self.assertEqual(dni, sorted(dni), "terminy progów muszą rosnąć")
        for p in z["progi"]:
            if p.get("do"):
                self.assertTrue(p.get("termin"), f'{p["nazwa"]}: jest data „do”, brak tekstu terminu')
        trasy = {t["nazwa"] for t in self.grom["trasy"]}
        self.assertTrue({r["trasa"] for r in z["cennik"]} <= trasy)

    def test_images_exist(self):
        g = self.grom
        files = [g["edycja"]["zdjecie_glowne"], g["panorama"]]
        files += [k["zdjecie"] for k in g["o_nas"]["komenda"] + g["o_nas"]["zespol"] if k.get("zdjecie")]
        files += [d["zdjecie"] for d in g["dyscypliny"]] + [n["plik"] for n in g["naglowki"].values()]
        for name in files:
            self.assertTrue((ROOT / "static/grom/img" / name).exists(), name)

    def test_pages_render_with_title_and_menu(self):
        for path in GROM_PAGES:
            html = self.html(path)
            self.assertIn("<title>", html, path)
            nav = re.search(r"<nav[^>]*>(.*?)</nav>", html, re.S).group(1)
            for url in ["/grom/trasy/", "/grom/pierwszy-raz/", "/grom/zapisy/", "/grom/zawodnik/", "/grom/wyniki/", "/grom/o-nas/"]:
                self.assertIn(f'href="{url}"', nav, f"{path}: brak {url} w menu")
            self.assertIn('href="/grom/zapisy/">Zapisz ekipę', html, path)

    def test_start_shows_core_info(self):
        html = self.html("/grom/")
        e = self.grom["edycja"]
        for text in [e["data_tekst"], e["miejsce"], e["tytul"], f'{e["numer"]} {e["nazwa"]}', "Zapisz ekipę"]:
            self.assertIn(text, html)
        for t in self.grom["trasy"]:
            self.assertIn(f'{t["km"]} km', html)
        for d in self.grom["dyscypliny"]:
            self.assertIn(d["nazwa"], html)

    def test_start_page_sections(self):
        """Strona główna: co/gdzie/kiedy + zapisy, cztery etapy, fakty, odnośniki, galeria, pytania, social media."""
        g = self.grom
        html = self.html("/grom/")
        info = re.search(r'<p class="miejsce-data">(.*?)</p>', html, re.S).group(1)
        self.assertIn(g["edycja"]["miejsce"], info)
        self.assertIn(g["edycja"]["data_tekst"], info)
        self.assertIn('class="btn ghost" href="/grom/zapisy/">Zapisz ekipę', html)
        self.assertEqual(html.count('class="hx" href="/grom/trasy/"'), len(g["dyscypliny"]))
        for text in ["Na orientację", f'{len(g["klasyfikacje"])} kategorie', f'{len(g["trasy"])} długości tras']:
            self.assertIn(text, html)
        for url in ["/grom/trasy/", "/grom/pierwszy-raz/", "/grom/trasy/#poprzednie-edycje", "/grom/zawodnik/", "/grom/zapisy/"]:
            self.assertIn(f'href="{url}"', html, url)
        self.assertEqual(html.count('aria-controls="odp-'), len(g["faq"]))
        for q in g["faq"]:
            self.assertIn(q["odpowiedz"], html)
        for url in [g["kontakt"]["facebook"], g["kontakt"]["instagram"], f'mailto:{g["kontakt"]["email"]}']:
            self.assertIn(f'href="{url}"', html, url)

    def test_start_gallery_uses_flickr_photos(self):
        import app as app_module
        galeria = app_module.grom_galeria(self.grom)
        if galeria:
            self.assertLessEqual(len(galeria["zdjecia"]), self.grom["galeria"]["liczba"])
            html = self.html("/grom/")
            for z in galeria["zdjecia"]:
                self.assertIn(z, html)
            self.assertIn(galeria["album"]["url"], html)

    def test_first_time_page(self):
        html = self.html("/grom/pierwszy-raz/")
        pr = self.grom["pierwszy_raz"]
        for k in ("czym", "etapy", "kto", "wybor", "przygotowanie"):
            self.assertIn(pr[k]["tytul"], html)
        for d in self.grom["dyscypliny"]:
            self.assertIn(d["nazwa"], html)

    def test_archive_page_has_tracking(self):
        self.assertIn(self.grom["sledzgps"]["url"], self.html("/grom/wyniki/"))

    def test_subpages_show_their_content(self):
        g = self.grom
        trasy = self.html("/grom/trasy/")
        for k in g["klasyfikacje"]:
            self.assertIn(k["nazwa"], trasy)
        zapisy = self.html("/grom/zapisy/")
        for r in g["zapisy"]["cennik"]:
            self.assertIn(f'{r["ceny"][0]} zł', zapisy)
        zawodnik = self.html("/grom/zawodnik/")
        for q in g["faq"]:
            self.assertIn(q["pytanie"], zawodnik)
        trasy_html = self.html("/grom/trasy/")
        for e in g["archiwum"]:
            self.assertIn(f'{e["numer"]} edycja', trasy_html)
        for e in g["sledzgps"]["edycje"]:
            self.assertIn(f'>{e["rok"]}<', trasy_html)
            for s in e["trasy"]:
                self.assertIn(s["url"], trasy_html)
        for k in g["o_nas"]["komenda"]:
            self.assertIn(k["imie"], self.html("/grom/o-nas/"))

    def test_missing_data_shows_soon(self):
        """Bez linku do formularza, bazy i listy startowej strona pokazuje „wkrótce”, a przycisk nie prowadzi donikąd."""
        g = self.grom
        if not g["zapisy"]["formularz"]:
            self.assertIn("Formularz wkrótce", self.html("/grom/zapisy/"))
        if not g["edycja"]["baza"]:
            self.assertIn("Baza rajdu: wkrótce", self.html("/grom/zawodnik/"))
        if not g["lista_startowa"]:
            self.assertIn("Lista ekip pojawi się", self.html("/grom/zapisy/"))
        if not g["zapisy"]["wplata"]["konto"]:
            self.assertIn("Dane do wpłaty podamy", self.html("/grom/zapisy/"))

    def test_assets_and_anchors_resolve(self):
        for path in GROM_PAGES:
            html = self.html(path)
            for url in re.findall(r"url\('(/[^']+)'\)", html):
                self.assertEqual(self.client.get(url).status_code, 200, f"{path} -> {url}")
            for anchor in re.findall(r'href="#([^"]+)"', html):
                self.assertIn(f'id="{anchor}"', html, f"{path}: #{anchor}")
        self.assertIn('id="cennik"', self.html("/grom/zapisy/"))  # cel linku ze Startu


if __name__ == "__main__":
    unittest.main()
