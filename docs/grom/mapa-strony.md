# Błękitny Grom 2027 – mapa strony

Strona rajdu **Błękitny Grom – X edycja, 10 kwietnia 2027, Puszcza Notecka** (baza zostanie podana później). Adres: `blekitna14.org/grom/`, w tej samej aplikacji Flask co strona szczepu (osobny zestaw szablonów w `templates/grom/`, dane w `data/grom.yml`, zasoby w `static/grom/`). Stara strona z katalogu `grom/` zostaje, dopóki nie przełączymy. Podstawa: stara strona Gromu oraz research ([research.md](research.md)). Kierunek graficzny: „Kadry” (ciemna, duże zdjęcia, lekko zaokrąglone kształty jak na stronie szczepu), makiety w `docs/grom/makiety/`.

## Zasady
- Jedna najważniejsza akcja: **Zapisz ekipę**. Stały przycisk w nagłówku i w hero.
- Zawodnik znajduje trasę, termin, cennik i dokumenty w maksymalnie dwóch kliknięciach.
- Treści dochodzą stopniowo: strona bez danych pokazuje „wkrótce”, a nie pustą sekcję. Dane z 2025 r. są oznaczone jako „do potwierdzenia”, dopóki ich nie zatwierdzimy (flagi `*_potwierdzone` w `data/grom.yml`).
- Edycje jako archiwum (I–X), a nie nadpisywanie starych danych.
- Design: błyskawica jako motyw, kolory z logo (granat, pomarańcz, błękit, żółć).

## Drzewo strony
Osobnej strony „Rajd” nie ma: jej treść rozdzieliliśmy między Start, Trasy i Dla zawodnika.
```
/grom/                  Start
├── /grom/trasy/        Trasy (krótka, długa, klasyfikacje, informator)
├── /grom/pierwszy-raz/ Pierwszy raz (czym jest rajd przygodowy, jak wybrać trasę i się przygotować)
├── /grom/zapisy/       Zapisy (kto, cennik, wpłata, formularz, regulamin)
├── /grom/zawodnik/     Dla zawodnika (co zabrać, dzień rajdu, miejsce i baza, dokumenty, FAQ)
├── /grom/wyniki/       Wyniki i ekipy (lista startowa, wyniki, archiwum edycji)
├── /grom/przedgrom/    PrzedGROM (trening)
└── /grom/o-nas/        O nas (organizator, komenda, kontakt)
```
Nawigacja: Trasy · Pierwszy raz · Zapisy · Dla zawodnika · Wyniki · O nas, oraz przycisk **Zapisz ekipę**; logo prowadzi na Start. PrzedGROM jest linkowany ze Startu i z Zapisów. Stopka: kontakt, baza, partnerzy, media społecznościowe, link do strony szczepu (blekitna14.org).

## Strony i zawartość
| Strona | Zawartość | Źródło treści |
|---|---|---|
| **Start** | hero ze zdjęciem, pełną nazwą, datą i miejscem (zapisy przyciskiem w nagłówku), „Czym jest Grom?” (cztery etapy w plastrze sześciokątów, na orientację, 2 kategorie, 2 długości tras), „Dowiedz się więcej” (odnośniki do podstron), mała galeria z Flickra, pytania i odpowiedzi w sześciokątach, panorama „Zbierzcie ekipę” z odliczaniem, social media i kontakt | stary Grom + nowe |
| **Pierwszy raz** | czym jest rajd przygodowy, z czego składa się Grom, kto startuje, wybór trasy, jak się przygotować (opis ogólny, do przejrzenia przez komendę) | nowe |
| **Trasy** | dwie trasy (Krótka, Długa): dystans, limit czasu, wiek, etapy, liczba zadań specjalnych; punkty żywieniowe; klasyfikacje Harcerska i Open; dokumenty (informator techniczny) | stary `info`, część `orajdzie` |
| **Zapisy** | status zapisów i przycisk formularza, „powiadom mnie” (mail), kto może się zgłosić, cennik w progach terminowych, dane do wpłaty, co wchodzi w wpisowe, zasady (skład ekipy, faktura), link do PrzedGROM | stary `zgloszenia` |
| **Dla zawodnika** | co zabrać, dzień rajdu (harmonogram), miejsce i baza, warunki w bazie, nocleg, dojazd i parking, dokumenty (informator, regulamin), FAQ | stary `orajdzie` + nowe |
| **Wyniki** | lista startowa (przed rajdem), wyniki 2027 (po), archiwum edycji (karta na edycję z albumem zdjęć; podstrony z wynikami później) | stary `wyniki`, Flickr |
| **PrzedGROM** | trening: opis, parametry, zasady (3–4 os., min. 1 pełnoletnia, różne płcie), termin i zapisy | stary `przedgrom` |
| **O nas** | organizator Błękitna XIV, komenda rajdu, kontakt (`blekitnygrom@zhp.net.pl`, telefon, adres), media społecznościowe | stary `onas` |

## Dane (`data/grom.yml`)
`edycja` (numer, rok, data, miejsce, baza, tytuł), `naglowki` (zdjęcie nagłówka każdej podstrony), `dyscypliny[]`, `trasy[]` (dystans, limit, wiek, etapy, zadania), `klasyfikacje[]`, `zapisy` (status, formularz, progi i cennik, wpłata, w wpisowym, zasady), `zawodnik` (pakowanie, dzień, miejsce, dokumenty), `faq[]`, `przedgrom`, `wyniki` (lista startowa, wyniki), `archiwum[]` (edycje z id albumu Flickra), `o_nas` (opis, komenda), `kontakt`, `partnerzy[]`.

## Stan wdrożenia (wersja 0.1)
Wszystkie strony z drzewa są zrobione w układzie „Kadry”. Wiele treści to dane z 2025 r. oznaczone „do potwierdzenia” albo „wkrótce”.
Jeszcze nie ma: podstron z wynikami poszczególnych edycji (jest karta z albumem), list startowych (czekamy na zapisy), formularza „powiadom mnie” z zapisem adresów (jest link mailowy), zdjęć w wyższej rozdzielczości.

## Otwarte
- baza rajdu, ceny i terminy zapisów 2027 (do uzupełnienia),
- czy PrzedGROM wraca w 2027 (strona ma flagę `przedgrom.potwierdzony`),
- zdjęcia z poprzednich edycji (kto dostarcza, w jakiej jakości),
- link do formularza zgłoszeniowego i dane do wpłaty,
- skład komendy 2027 i lista partnerów (dziś skład z 2025 r.),
- daty i miejsca edycji I–III do archiwum.
