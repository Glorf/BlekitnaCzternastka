# Błękitny Grom 2027 – mapa strony

Strona rajdu **Błękitny Grom – X edycja, 10 kwietnia 2027, Puszcza Notecka** (baza zostanie podana później). Adres: `blekitna14.org/grom/`, docelowo w tej samej aplikacji Flask co strona szczepu (osobny zestaw szablonów i dane w `data/grom.yml`). Stara strona z katalogu `grom/` zostaje, dopóki nie przełączymy. Podstawa: stara strona Gromu oraz research ([research.md](research.md)).

## Zasady
- Jedna najważniejsza akcja: **Zapisz ekipę**. Stały przycisk w nagłówku i w hero.
- Zawodnik znajduje trasę, termin, cennik i dokumenty w maksymalnie dwóch kliknięciach.
- Treści dochodzą stopniowo: strona bez danych pokazuje „wkrótce", a nie pustą sekcję.
- Edycje jako archiwum (I–X), a nie nadpisywanie starych danych.
- Design: błyskawica jako motyw, kolory z logo (granat, pomarańcz, błękit, żółć); tło i kształty do ustalenia na etapie makiet.

## Drzewo strony
```
/grom/                  Start
├── /grom/rajd/         Rajd (o rajdzie, dzień rajdu, miejsce)
├── /grom/trasy/        Trasy (krótka, długa, klasyfikacje)
├── /grom/zapisy/       Zapisy (cennik, wpłata, formularz, dokumenty)
├── /grom/zawodnik/     Dla zawodnika (co zabrać, harmonogram, dojazd, FAQ)
├── /grom/wyniki/       Wyniki i ekipy (lista startowa, wyniki, archiwum edycji)
├── /grom/przedgrom/    PrzedGROM (trening)
└── /grom/o-nas/        O nas (organizator, kadra, kontakt)
```
Nawigacja: Rajd · Trasy · Zapisy · Dla zawodnika · Wyniki · O nas, oraz przycisk **Zapisz ekipę**. PrzedGROM jest linkowany ze Startu i z Zapisów. Stopka: partnerzy, patronaty, media społecznościowe, link do strony szczepu (blekitna14.org).

## Strony i zawartość
| Strona | Zawartość | Źródło treści |
|---|---|---|
| **Start** | hero z logo 2027, data i miejsce, odliczanie, „Zapisz ekipę", kafelki liczb (2 trasy, km, limit, ekipa), „Czym jest Grom" (3 zdania), zdjęcia z poprzednich edycji, skrót tras, ścieżka „pierwszy raz? PrzedGROM", partnerzy | stary Grom + nowe |
| **Rajd** | opis, dyscypliny (bieg na orientację, rower, kajaki, zadania specjalne), jak wygląda dzień, termin, miejsce (Puszcza Notecka), baza (wkrótce), nocleg w bazie | stary `orajdzie` |
| **Trasy** | karty Krótka / Długa: wiek, dystans, limit czasu, dyscypliny, liczba zadań specjalnych; klasyfikacje Harcerska i OPEN; informator techniczny do pobrania | stary `info` |
| **Zapisy** | kto może się zgłosić, harmonogram zapisów, cennik w progach terminowych, dane do wpłaty, formularz, regulamin, co wchodzi w wpisowe, newsletter „powiadom mnie" | stary `zgloszenia` |
| **Dla zawodnika** | co zabrać, harmonogram dnia, dojazd i parking, nocleg, FAQ | nowe (wzór: Tropiciel) |
| **Wyniki** | lista startowa (przed rajdem), wyniki (po), archiwum edycji I–IX (podstrona na edycję) | stary `wyniki` |
| **PrzedGROM** | trening: trasa, zasady (3–4 os., min. 1 pełnoletnia, różne płcie), zapisy | stary `przedgrom` |
| **O nas** | organizator Błękitna XIV, komenda i kadra, kontakt (`blekitnygrom@zhp.net.pl`, telefon) | stary `onas` |

## Dane (docelowo `data/grom.yml`)
`edycja` (numer, rok, data, miejsce, baza), `trasy[]` (nazwa, wiek, km, limit, dyscypliny, zadania), `klasyfikacje[]`, `cennik[]` (próg terminu × klasyfikacja × trasa), `zapisy` (od–do, link do formularza), `dokumenty[]` (informator, regulamin), `faq[]`, `kadra[]`, `partnerzy[]` (grupy), `archiwum[]` (edycje z wynikami).

## Otwarte
- baza rajdu, ceny i terminy zapisów 2027 (do uzupełnienia),
- czy PrzedGROM wraca w 2027,
- zdjęcia z poprzednich edycji (kto dostarcza),
- link do formularza zgłoszeniowego i dane do wpłaty.
