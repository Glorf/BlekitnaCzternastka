"""Testy strony: python -m unittest discover tests"""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app import app, load_grom, load_site  # noqa: E402

PAGES = ["/", "/druzyny/", "/oboz/", "/archiwum/", "/kontakt/", "/procent/", "/grom/"]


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


class GromTests(unittest.TestCase):
    """Strona rajdu /grom/ i jej dane (data/grom.yml)."""

    def setUp(self):
        self.grom = load_grom()
        self.client = app.test_client()

    def test_texts_are_strings(self):
        g = self.grom
        for t in [g["wstep"], g["ekipa"], g["edycja"]["tytul"], g["edycja"]["nazwa"], g["klasyfikacje"]]:
            self.assertIsInstance(t, str)
        for d in g["dyscypliny"]:
            self.assertIsInstance(d["opis"], str, d["nazwa"])
        for t in g["trasy"]:
            for k in ("limit", "wiek", "zadania"):
                self.assertIsInstance(t[k], str, t["nazwa"])
            self.assertIsInstance(t["km"], (int, float), t["nazwa"])

    def test_images_exist(self):
        g = self.grom
        files = [g["edycja"]["zdjecie_glowne"], g["panorama"], g["przedgrom"]["zdjecie"]]
        files += [d["zdjecie"] for d in g["dyscypliny"]]
        for name in files:
            self.assertTrue((ROOT / "static/grom/img" / name).exists(), name)

    def test_page_shows_core_info(self):
        html = self.client.get("/grom/").get_data(as_text=True)
        e = self.grom["edycja"]
        for text in [e["data_tekst"], e["miejsce"], e["tytul"], f'{e["numer"]} {e["nazwa"]}', "Zapisz ekipę"]:
            self.assertIn(text, html)
        for t in self.grom["trasy"]:
            self.assertIn(f'{t["km"]} km', html)
        for d in self.grom["dyscypliny"]:
            self.assertIn(d["nazwa"], html)

    def test_missing_data_shows_soon(self):
        """Bez linku do formularza i bazy strona pokazuje „wkrótce”, a przycisk nie prowadzi donikąd."""
        g = self.grom
        if not g["zapisy"]["formularz"]:
            self.assertIn("Zapisy ruszą wkrótce", self.client.get("/grom/").get_data(as_text=True))
        if not g["edycja"]["baza"]:
            self.assertIn("Baza rajdu: wkrótce", self.client.get("/grom/").get_data(as_text=True))

    def test_assets_and_anchors_resolve(self):
        html = self.client.get("/grom/").get_data(as_text=True)
        for url in re.findall(r"url\('(/[^']+)'\)", html):
            self.assertEqual(self.client.get(url).status_code, 200, url)
        for anchor in re.findall(r'href="#([^"]+)"', html):
            self.assertIn(f'id="{anchor}"', html, anchor)


if __name__ == "__main__":
    unittest.main()
