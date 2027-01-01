# Plan pracy do 11 listopada 2026

Założenie: około 4 godziny dziennie od 3 do 10 listopada, łącznie około 32 godziny. Cel na wieczór 10 listopada: kompletna wersja robocza pracy, działający i odtwarzalny kod, tabele i wykresy z rzeczywistych eksperymentów. Pozostające prace: korekta, uwagi promotora i wymagania formalne. To ambitny plan; jego wykonalność zależy również od dostępności danych i obecnego stanu kodu.

## Stan na podstawie przekazanego PDF

- Dokument ma 19 stron PDF, ale wiele stron zawiera wyłącznie nagłówki.
- Rozwinięty jest przede wszystkim podrozdział 2.2 dotyczący stóp zwrotu i ich charakterystyk.
- Podrozdział 2.1 wymaga rozwinięcia; 2.3 i 2.4 wymagają napisania.
- Rozdziały 3–8 to obecnie struktura do wypełnienia.
- Wstęp wymaga dopracowania celu, zakresu i pytań badawczych oraz usunięcia nieuzasadnionych ocen metod.
- Rozdział 10 dotyczy metod opisanych już w planowanym rozdziale 3: przenieść przydatną treść do rozdziału 3.
- W przekazanej wersji nie ma bibliografii. Źródła należy dodawać podczas pisania.
- Kod i dane nie zostały jeszcze udostępnione ani ocenione. Folder roboczy był pusty przed analizą PDF.

## Zakres eksperymentu

- Dane dzienne dotyczące NASDAQ-100, ze stałym zakresem dat i zapisanym lokalnie zbiorem wejściowym.
- Dwa modele: Random Forest i XGBoost. Bez dodawania kolejnych rodzin modeli.
- Jedno jasno zdefiniowane zadanie klasyfikacji kierunku zmiany i jeden horyzont prognozy.
- Niewielki zestaw cech wyliczanych wyłącznie z informacji dostępnych w chwili podejmowania decyzji.
- Walidacja chronologiczna walk-forward oraz końcowy okres testowy niewykorzystywany do wyboru ustawień.
- Prosty punkt odniesienia dla klasyfikacji i Buy & Hold dla strategii.
- Strategia long/cash: ekspozycja długa albo brak ekspozycji, z kosztami zmiany pozycji.
- Jawne określenie instrumentu inwestycyjnego albo założenia hipotetycznej ekspozycji na indeks.
- Dokładne uzgodnienie chwili generowania sygnału, wykonania transakcji i okresu naliczania zwrotu. Sygnał wykorzystujący zamknięcie sesji nie może automatycznie zakładać wykonania po tej samej cenie.
- Wynik negatywny również jest wynikiem badania. Nie dostrajać strategii do końcowego testu w celu uzyskania przewagi.

## Harmonogram

| Dzień | Pierwsze 2 godziny | Drugie 2 godziny | Wynik dnia |
|---|---|---|---|
| 3 XI | Ustalenie danych, instrumentu, celu prognozy i osi czasu transakcji; pobranie i kontrola danych | Cechy, etykieta, chronologiczny podział i pierwszy model bazowy | Pierwszy kompletny przebieg od danych do prognoz |
| 4 XI | Random Forest i XGBoost; zapis konfiguracji i prognoz | Pierwsza symulacja long/cash z kosztami i porównaniem Buy & Hold | Działający eksperyment od danych do krzywej kapitału |
| 5 XI | Walidacja walk-forward i mały, z góry ograniczony zestaw ustawień | Kontrola braku informacji z przyszłości; sprawdzenie etykiet, kosztów i transakcji | Ustalona metodyka i zamknięty wybór ustawień |
| 6 XI | Końcowy test, zapis tabel i wykresów; kontrola możliwości ponownego uruchomienia | Opis danych i implementacji: rozdziały 4 i 5 | Komplet wyników oraz opis badania |
| 7 XI | Rozdział 3: klasyfikacja, drzewa, RF, boosting, XGBoost i miary jakości | Uzupełnienie 2.1, 2.3 i 2.4 oraz ujednolicenie oznaczeń w 2.2 | Spójna część teoretyczna ze źródłami |
| 8 XI | Rozdział 6 na podstawie zapisanych wyników modeli | Rozdział 7: reguły strategii, koszty, ryzyko i porównanie z Buy & Hold | Opis wyników predykcyjnych i inwestycyjnych |
| 9 XI | Dyskusja, ograniczenia i podsumowanie: rozdziały 8 i 9 | Poprawa wstępu, bibliografii i odwołań; scalenie powtarzających się treści | Pełny tekst bez pustych podrozdziałów |
| 10 XI | Sprawdzenie zgodności tekstu z kodem i tabelami; ponowne uruchomienie eksperymentu | Przegląd PDF, poprawki, kopia zapasowa i przygotowanie wersji do konsultacji | Wersja robocza gotowa do przekazania promotorowi |
| 11 XI | Bieg; ewentualnie krótki przegląd listy pozostałych korekt | Rezerwa, bez planowania dużych eksperymentów | Główna praca zakończona przed biegiem |

Jeśli pierwsze dwa dni nie przyniosą działającego eksperymentu, ograniczyć strojenie i liczbę cech. Zachować walidację chronologiczną, poprawne wykonanie transakcji, koszty i końcowy test. Jeśli zabraknie czasu, celem pozostaje uczciwa, kompletna wersja robocza, a nie deklaracja gotowości do złożenia.

## Co musi być gotowe 10 listopada

- [ ] Dane zapisane wraz ze źródłem, zakresem dat i opisem czyszczenia.
- [ ] Jasna definicja etykiety, horyzontu i informacji dostępnych dla modelu.
- [ ] Oba modele oraz punkt odniesienia uruchomione w tym samym schemacie oceny.
- [ ] Ustawienia wybierane bez wykorzystywania końcowego testu.
- [ ] Prognozy testowe zapisane z datami.
- [ ] Sprawdzona zgodność sygnałów z możliwymi momentami transakcji.
- [ ] Symulacja uwzględniająca koszty oraz porównywalny benchmark.
- [ ] Tabela miar klasyfikacji, tabela wyników strategii i krzywe kapitału.
- [ ] Kod możliwy do uruchomienia ponownie według krótkiej instrukcji.
- [ ] Wypełnione rozdziały, bibliografia i wnioski wynikające z obliczeń.
- [ ] Przejrzany wynikowy PDF i kopia zapasowa.

## Najbliższy krok

Udostępnić pliki źródłowe pracy, np. projekt LaTeX, oraz istniejący kod i dane, jeśli już są. Jeśli kod jeszcze nie powstał, zacząć od jednej kompletnej ścieżki: dane → cechy i etykieta → podział chronologiczny → model → prognozy → symulacja. Nie czekać z kodem do ukończenia teorii.
