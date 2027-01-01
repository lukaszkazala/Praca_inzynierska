# Analiza kodu projektu NASDAQ-100 i materiał do części praktycznej pracy
Data przeglądu: 30 listopada 2026 r.

## 1. Ocena projektu i zakres przeglądu

Projekt stanowi działający, odtwarzalny eksperyment porównujący Random Forest i XGBoost w prognozowaniu kierunku dziennej zmiany NASDAQ-100 oraz wykorzystujący ich prognozy w strategii pozycja długa/gotówka. Nadaje się jako podstawa części praktycznej pracy. Wyniki nie uzasadniają jednak stwierdzenia, że modele bardzo dobrze przewidują kierunek rynku. Przewaga klasyfikacyjna jest mała, a korzystniejszy wynik strategii w całym badaniu silnie zależy od przebiegu badanego okresu, zwłaszcza 2022 roku.

Sprawdzono dostępną lokalną kopię projektu nasdaq100: main.py, konfigurację, wszystkie moduły src, testy, kod obu notebooków, zapisane prognozy, dzienniki strategii, miary i wykresy. Zestawiono implementację z aktualną dostępną prezentacją i przesłanymi fragmentami tekstu pracy. Pełnego bieżącego dokumentu pracy nie było w dostępnych materiałach, dlatego nie jest to potwierdzenie zgodności każdego jej zdania z kodem.

Dane wejściowe kończą się 2 października 2026 r. Przegląd nie polegał na pobieraniu nowszych notowań. Nie zmieniano kodu eksperymentu, hiperparametrów, cech ani progu.

Wykonane sprawdzenia:
- uruchomiono istniejące testy: 20 zaliczonych, 0 niezaliczonych;
- ponownie wykonano cały eksperyment w osobnym katalogu wyników;
- porównano 23 wynikowe pliki CSV: 19 miało identyczną odczytaną zawartość, a 4 różniły się wyłącznie w granicach tolerancji numerycznej rtol=1e-10, atol=1e-12;
- potwierdzono zgodność skrótów danych i kodu z manifestem pierwotnego eksperymentu z 23 listopada 2026 r.;
- potwierdzono zgodność wersji sześciu bibliotek zapisanych w manifeście;
- niezależnie odtworzono etykiety, zwroty wykonania, koszty, kapitalizację i warunki dostępności etykiet;
- sprawdzono, że obliczenie cech na uciętym szeregu daje takie same wcześniejsze cechy jak obliczenie ich na pełnym szeregu;
- obejrzano oba wykresy wynikowe.

Nie wykryto błędu rozliczenia kapitału ani wykorzystania przyszłych etykiet w sprawdzonym przebiegu. To wynik konkretnych kontroli, a nie formalny dowód poprawności każdego możliwego wejścia.

## 2. Co dokładnie robią pliki

| Plik | Rola w badaniu | Co warto opisać w pracy |
|---|---|---|
| src/data.py | Odczyt i opcjonalne pobieranie danych, normalizacja nagłówków, kontrola jakości | Źródło, częstotliwość, format, wykrywane błędy i sposób traktowania braków |
| src/analysis.py | Proste i logarytmiczne stopy zwrotu, statystyki, ADF, ACF | Przekształcenie cen i empiryczne właściwości szeregu |
| src/features.py | Wskaźniki, 10 cech wejściowych, etykiety i okresy przyszłych wyników | Dokładne znaczenie cech oraz ich dostępność w czasie |
| src/models.py | Modele, roczne uczenie walk-forward, dobór parametrów i klasyfikacja | Chronologia badania, model bazowy, wybór parametrów, miary jakości |
| src/backtest.py | Pozycje, zmiany pozycji, koszty, kapitał, ryzyko | Reguła strategii i wszystkie założenia wykonania |
| main.py | Uruchamianie przygotowania danych, walidacji i testu, zapis wyników | Przebieg całego eksperymentu i odtwarzalność |
| config.json | Daty, parametry, próg, koszty, ziarno losowania | Tabela ustawień eksperymentu |
| notebooks/01_data.ipynb | Przegląd danych i statystyk | Pomoc w analizie, bez osobnej logiki modelowania |
| notebooks/02_results.ipynb | Odczyt gotowych wyników | Przegląd tabel i wykresów |
| tests/test_pipeline.py | Kontrola danych, cech, osi czasu i rozliczeń | Sposób weryfikacji implementacji |

To autorska implementacja procedury badawczej wykorzystująca gotowe implementacje modeli z bibliotek. Nie należy pisać, że od podstaw zaimplementowano algorytm budowania Random Forest lub XGBoost.

## 3. Zbiór danych i jego jakość

| Właściwość | Wynik |
|---|---|
| Źródło według dokumentacji projektu | Yahoo Finance przez yfinance |
| Symbol | ^NDX |
| Częstotliwość eksperymentu | Dzienna |
| Początek danych | 2000-01-03 |
| Koniec danych | 2026-10-02 |
| Liczba sesji | 6728 |
| Kolumny surowe | Adj Close, Close, High, Low, Open, Volume |
| Wiersze po zbudowaniu cech | 6695 |
| Początkowe wiersze pominięte | 33 |
| Pierwsza pełna obserwacja cech | 2000-02-18 |
| Znane etykiety w całej tabeli cech | 6694 |
| Kompletne przyszłe okresy wykonania w całej tabeli | 6693 |

W badaniu nie wykorzystuje się danych pięciominutowych ani godzinowych. Obecność funkcji do ich pobierania w data.py nie oznacza, że uczestniczą w eksperymencie.

Loader obsługuje zwykły CSV oraz dwupoziomowy nagłówek Yahoo. Sprawdza daty, kolejność i duplikaty, brakujące i nieskończone wartości, dodatniość cen, relacje OHLC i nieujemność wolumenu. Nie uzupełnia cen poprzednią obserwacją i nie tworzy sztucznych sesji.

W obecnym zbiorze nie wykryto braków komórkowych, błędnych dat, duplikatów, nieuporządkowanych dat, nieskończoności, niedodatnich cen, niespójnego OHLC ani ujemnego wolumenu. Adj Close i Close są w tym CSV identyczne.

Ograniczenie: licznik missing_dates opisuje nieprawidłowe/puste znaczniki dat, a nie brak każdej oczekiwanej sesji w historycznym kalendarzu giełdy. Nie przeprowadzono niezależnego audytu kompletności sesji i zgodności wszystkich cen z drugim dostawcą. W pracy lepiej napisać „dane przeszły zaimplementowane kontrole jakości” niż „udowodniono pełną poprawność danych”.

Same 6728 sesji nie gwarantują skuteczności modeli. Istotna jest również liczba obserwacji poza próbą i zmienność zależności w czasie. Test obejmuje około 4 lata i 9 miesięcy, więc nie pokazuje zachowania strategii we wszystkich możliwych warunkach rynkowych.

## 4. Stopy zwrotu i statystyki do opisania

W kodzie:
- Return = C_t / C_(t-1) - 1;
- Log_Return = ln(C_t / C_(t-1)).

Pierwsza stopa zwrotu jest nieznana i pozostaje brakiem. Braki nie są automatycznie zamieniane na zera.

Dla 6727 dziennych obserwacji:

| Statystyka | Prosta stopa zwrotu | Logarytmiczna stopa zwrotu |
|---|---:|---:|
| Średnia dzienna | 0,04577% | 0,03115% |
| Mediana dzienna | 0,10571% | 0,10566% |
| Dzienne odchylenie standardowe | 1,71206% | 1,70938% |
| Minimum | -12,19322% | -13,00315% |
| Maksimum | 18,77131% | 17,20297% |
| Skośność | 0,29007 | 0,04882 |
| Nadmiar kurtozy | 7,90102 | 7,16900 |

Odchylenie standardowe logarytmicznych zwrotów przeskalowane przez sqrt(252) wynosi około 27,14% rocznie. Jest to konwencjonalna annualizacja. Przy zależnościach czasowych nie jest to dokładny wzór na wariancję sumy rocznych zwrotów. Nie należy interpretować 27,14% jako prognozy rocznej straty ani jej górnej granicy.

Wariancja i odchylenie standardowe mają mianownik n-1. Skośność i nadmiar kurtozy są liczone z momentów empirycznych z mianownikiem n. Wyniki tych dwóch ostatnich miar mogą więc różnić się od domyślnych estymatorów pandas.

Wnioski:
1. Średni dzienny zwrot jest mały względem dziennej zmienności. Dodatnia średnia nie oznacza, że każdy dzień jest wzrostowy.
2. Skośność logarytmicznych zwrotów jest bliska zeru, ale nie świadczy to o normalności rozkładu.
3. Nadmiar kurtozy około 7,17 wskazuje na silne odstępstwo od rozkładu normalnego pod względem czwartego momentu; wynik jest zgodny z występowaniem dużych zmian. Bez dodatkowych testów nie należy deklarować dopasowania konkretnego rozkładu.
4. Odchylenie standardowe mierzy rozproszenie zarówno zmian dodatnich, jak i ujemnych. Nie jest wyłącznie miarą strat.
5. Przy podawaniu ekstremów trzeba odróżniać proste i logarytmiczne stopy zwrotu.

Te statystyki opisują całą zapisaną historię. Nie są wynikami testu strategii w latach 2022–2026.

## 5. ADF i autokorelacja

ADF wykonano dla logarytmu poziomu zamknięcia oraz logarytmicznych stóp zwrotu. Użyto stałej, bez deterministycznego trendu, z doborem opóźnień według AIC.

| Szereg | Statystyka ADF | p-value | Liczba opóźnień |
|---|---:|---:|---:|
| ln(Close) | 1,10102 | 0,99523 | 18 |
| Logarytmiczne stopy zwrotu | -19,08888 | numerycznie 0,0 | 17 |

Hipoteza zerowa dotyczy obecności pierwiastka jednostkowego. Dla logarytmu cen brak podstaw do jej odrzucenia. Dla logarytmicznych stóp zwrotu zostaje odrzucona na typowych poziomach istotności. Numeryczne 0,0 nie oznacza matematycznie zerowego prawdopodobieństwa.

Nie należy z tego wyprowadzać zdania „udowodniono pełną stacjonarność stóp zwrotu”. Test nie potwierdza samodzielnie stałości wariancji ani nie wyklucza zmian reżimów. Również nieodrzucenie hipotezy dla cen nie jest dowodem jej prawdziwości.

Przykłady ACF:

| Opóźnienie w sesjach | ACF zwrotów | ACF modułów zwrotów |
|---|---:|---:|
| 1 | -0,07685 | 0,29766 |
| 2 | -0,04197 | 0,35428 |
| 5 | -0,01545 | 0,34232 |
| 10 | -0,00756 | 0,32237 |
| 20 | 0,01085 | 0,25413 |

Wnioski:
- autokorelacja samych zwrotów jest znacznie słabsza niż ich modułów;
- wielkość zmian wykazuje wyraźniejszą trwałość niż sam znak zmiany;
- wyniki są zgodne z występowaniem skupiania się zmienności;
- niewielka autokorelacja liniowa nie dowodzi niezależności obserwacji;
- ACF nie jest sama w sobie dowodem możliwości skonstruowania zyskownej strategii.

Obecny wykres nie zawiera przedziałów ufności ACF ani formalnego testu wielu opóźnień. Nie należy określać każdego widocznego współczynnika jako statystycznie istotnego bez dodatkowej analizy.

## 6. Dokładne cechy modelu

Model otrzymuje 10 cech znanych po zamknięciu sesji t:

| Cecha | Liczba kolumn | Znaczenie |
|---|---:|---|
| log_return_lag_0 … log_return_lag_4 | 5 | r_t, r_(t-1), …, r_(t-4) |
| volatility_20 | 1 | Odchylenie standardowe ostatnich 20 logarytmicznych zwrotów, ddof=1 |
| rsi_14 | 1 | RSI z wygładzaniem Wildera, okres 14 |
| roc_10 | 1 | Procentowa zmiana ceny w ciągu 10 sesji |
| macd_relative | 1 | [EMA(12)-EMA(26)] / C_t |
| macd_hist_relative | 1 | [MACD-EMA(9) z MACD] / C_t |

Lag 0 jest bieżącym zwrotem, a nie przyszłą informacją: sygnał powstaje po zamknięciu t.

volatility_20 nie jest annualizowane w wejściu modelu. Jest dzienną zmiennością obliczoną w ruchomym oknie. Względne wersje MACD ograniczają zależność skali wskaźnika od poziomu indeksu. Nie gwarantują stacjonarności cechy.

RSI rozpoczyna obliczenia od średnich wzrostów i spadków z pierwszych 14 zmian. Następnie stosuje wygładzanie Wildera. Dla płaskiego szeregu przyjęto RSI=50; dla samych wzrostów 100, dla samych spadków 0.

Każda EMA jest inicjalizowana średnią z pierwszych n dostępnych wartości, a potem używa wagi 2/(n+1). MACD wymaga 26 cen, a linia sygnału dodatkowych dostępnych wartości MACD. Dlatego pełny wektor cech powstaje od pozycji 33, czyli po pominięciu 33 początkowych wierszy.

W tabeli oblicza się również momentum_10, surowe MACD, linię sygnału i histogram, ale nie wszystkie te kolumny trafiają do modelu. Momentum w punktach nie jest cechą uczącą; używany jest ROC. Open służy do wyniku strategii, High/Low m.in. do kontroli OHLC, a Volume nie jest cechą modelu.

Kod przekazuje do fit i predict_proba wyłącznie FEATURE_COLUMNS. To istotne, ponieważ ta sama tabela zawiera również przyszłe etykiety i zwroty. Nie wolno zastąpić tej jawnej listy „wszystkimi kolumnami numerycznymi”.

Nie dopasowuje się standaryzacji na całej próbie. W opisanym eksperymencie modele drzewiaste nie mają osobnego etapu standaryzowania cech.

## 7. Etykieta i oś czasu

Etykieta:
y_t = 1, gdy C_(t+1) / C_t - 1 > 0;
y_t = 0 dla spadku i braku zmiany.

Prognozuje się kierunek zmiany, a nie dokładną cenę ani wielkość przyszłego zwrotu. Wartość score jest oceną modelu dla klasy wzrostowej, a nie przewidywaną stopą zwrotu.

| Moment | Dostępna informacja lub działanie |
|---|---|
| Po zamknięciu t | Można policzyć x_t i zna się y_(t-1) |
| Po zamknięciu t | Powstaje score i decyzja przy progu 0,5 |
| Otwarcie t+1 | Zmiana ekspozycji zgodnie z sygnałem |
| Zamknięcie t+1 | Poznanie y_t |
| Otwarcie t+2 | Koniec okresu zwrotu przypisanego sygnałowi t |

Najważniejsze rozróżnienie:
- klasyfikacja: zamknięcie t → zamknięcie t+1;
- wykonanie strategii: otwarcie t+1 → otwarcie t+2.

To różne cele. Kod realizuje to rozróżnienie świadomie, zgodnie z dostępną prezentacją. Jest to ograniczenie interpretacji przełożenia jakości klasyfikacji na wynik ekonomiczny. W teście znaki tych dwóch zwrotów zgadzały się w około 73,61% kompletnych przypadków, a korelacja samych zwrotów wynosiła około 0,6306. Wielkości te mają charakter opisowy.

Ostatnia etykieta pozostaje nieznana. Dwa ostatnie wiersze pełnej tabeli nie mają kompletnych przyszłych otwarć do wykonania. Nie uzupełnia się tych wyników zerem.

Możliwe przyszłe badanie: zdefiniowanie etykiety bezpośrednio przez zwrot otwarcie–otwarcie. Taka zmiana wymaga ponownego ustalenia dostępności etykiet, bo etykieta wiersza t byłaby znana dopiero przy otwarciu t+2. Nie wolno tylko zamienić wzoru y i zostawić bez przemyślenia tej samej osi czasu. Po obejrzeniu obecnego testu byłby to nowy wariant badania wymagający nowej niezależnej oceny.

## 8. Walidacja i uczenie

| Element | Faktyczna implementacja |
|---|---|
| Początek historii dostępnej do uczenia | Po rozgrzewce cech, od 2000-02-18 |
| Okres walidacyjny | 2018–2021 |
| Okres końcowego testu | 2022–2026-10-02 |
| Harmonogram dopasowania | Po zamknięciu pierwszej ocenianej sesji każdego roku |
| Okno treningowe | Rozszerzające się, cała dostępna wcześniejsza historia |
| Liczba wariantów | 2 dla RF i 2 dla XGBoost |
| Kryterium wyboru | Najmniejszy łączny LogLoss walidacyjny |
| Próg klasyfikacji | 0,5, stały |
| Ziarno losowania | 42 |
| Minimalna liczba przykładów uczących | 504 i obecność obu klas |
| Liczba prognoz walidacyjnych zwycięzcy | 1007 |
| Liczba prognoz testowych na model | 1191 |
| Liczba kompletnych okresów strategii | 1190 |

Nie jest to codzienne przeuczanie. Codziennie powstaje nowa prognoza na nowych cechach, ale parametry dopasowanego modelu są aktualizowane raz w roku.

Przy uczeniu w chwili t kod wymaga jednocześnie:
- data wektora cech < t;
- etykieta nie jest pusta;
- data poznania etykiety <= t.

W końcowym teście:

| Data dopasowania | Liczba wierszy treningowych | Ostatnia data cech treningowych | Ostatnia data poznania etykiety |
|---|---:|---|---|
| 2022-01-03 | 5503 | 2021-12-31 | 2022-01-03 |
| 2023-01-03 | 5754 | 2022-12-30 | 2023-01-03 |
| 2024-01-02 | 6004 | 2023-12-29 | 2024-01-02 |
| 2025-01-02 | 6256 | 2024-12-31 | 2025-01-02 |
| 2026-01-02 | 6506 | 2025-12-31 | 2026-01-02 |

W kolejnych latach model korzysta z już poznanych wcześniejszych etykiet okresu testowego. Jest to ocena sekwencyjna. Nie należy opisywać jej jako jednego modelu wytrenowanego na koniec 2021 r. i niezmienianego przez kolejne pięć lat.

Test nie uczestniczy w funkcji wyboru parametrów. Kod zapisuje wybór i sprawdza jego zgodność z danymi, konfiguracją i źródłami. To wspiera odtwarzalność, ale nie może potwierdzić, czy człowiek wcześniej nie oglądał wyników testu i nie podejmował pod ich wpływem decyzji.

## 9. Modele i wybrane ustawienia

Random Forest:
- 200 drzew;
- maksymalna głębokość 4;
- minimalnie 20 przykładów w liściu;
- max_features="sqrt";
- random_state=42, n_jobs=2;
- pozostałe ustawienia wynikają z używanej wersji scikit-learn.

Drugi sprawdzony wariant miał głębokość 8 i minimum 40 przykładów w liściu.

XGBoost:
- 150 drzew/kroków wzmacniania przy obecnej konfiguracji;
- maksymalna głębokość 2;
- learning_rate=0,03;
- reg_lambda=5;
- subsample=1,0 i colsample_bytree=1,0;
- objective="binary:logistic", eval_metric="logloss";
- tree_method="hist", base_score=0,5;
- random_state=42, n_jobs=2.

Drugi wariant miał głębokość 3 i reg_lambda=10. Nie badano każdego parametru oddzielnie: w obu rodzinach warianty różniły się jednocześnie więcej niż jedną wartością.

Wybrane warianty są lepsze pod względem walidacyjnego LogLoss od drugiego wariantu danej rodziny. Nie są dowiedzionymi globalnie optymalnymi ustawieniami.

| Model i wariant | LogLoss walidacyjny |
|---|---:|
| RF, głębokość 4, min_samples_leaf 20 — wybrany | 0,684007 |
| RF, głębokość 8, min_samples_leaf 40 | 0,685242 |
| XGBoost, głębokość 2, lambda 5 — wybrany | 0,684989 |
| XGBoost, głębokość 3, lambda 10 | 0,687172 |

Nie użyto early stopping ani rozległego GridSearchCV. Nie należy ich deklarować w opisie.

Ważna zgodność teorii z implementacją: RandomForestClassifier.predict_proba uśrednia prawdopodobieństwa przewidywane przez drzewa. Nie liczy jedynie odsetka twardych głosów 0/1. W teorii lepiej zapisać:
q_RF(x) = (1/B) sum_b p_b(y=1 | x).
Dopiero następnie stosuje się próg. Potwierdza to zarówno dokumentacja zainstalowanej biblioteki, jak i dokumentacja scikit-learn.

Model bazowy używa DummyClassifier(strategy="prior"). Zwraca proporcje klas z aktualnego treningu. Przy progu 0,5 w całym obecnym teście wybiera wzrost. Nie jest to prognoza losowego rzutu monetą.

## 10. Wyniki klasyfikacji i ich znaczenie

Wyniki poza próbą na 1191 prognozach:

| Miara | Random Forest | XGBoost | Model bazowy |
|---|---:|---:|---:|
| Accuracy | 54,8279% | 54,4081% | 54,6599% |
| Balanced Accuracy | 51,0061% | 50,7011% | 50,0000% |
| Precision dla wzrostu | 55,2074% | 55,0467% | 54,6599% |
| Recall dla wzrostu | 92,0123% | 90,4762% | 100,0000% |
| F1 dla wzrostu | 0,69009 | 0,68449 | 0,70684 |
| ROC-AUC | 0,51368 | 0,50153 | 0,46945 |
| LogLoss | 0,68836 | 0,69038 | 0,68905 |
| Brier Score | 0,24761 | 0,24862 | 0,24796 |
| Poprawne klasyfikacje | 653 | 648 | 651 |

Random Forest ma o 2 poprawne prognozy więcej niż model bazowy, czyli przewagę Accuracy około 0,168 punktu procentowego. XGBoost ma o 3 poprawne prognozy mniej.

Wniosek powinien brzmieć ostrożnie: RF uzyskał niewielką przewagę punktową w wybranych miarach, a XGBoost nie poprawił trafności względem bazowej reguły. Bez analizy niepewności nie można ogłosić statystycznie potwierdzonej przewagi żadnego modelu.

Wysoka czułość nie oznacza wykrywania wszystkich rodzajów zmian. Macierz pomyłek:

| Model | TN | FP | FN | TP |
|---|---:|---:|---:|---:|
| RF | 54 | 486 | 52 | 599 |
| XGBoost | 59 | 481 | 62 | 589 |
| Bazowy | 0 | 540 | 0 | 651 |

W teście wystąpiło 651 etykiet wzrostowych i 540 pozostałych. RF poprawnie rozpoznaje 54/540=10% przypadków klasy 0. XGBoost: 59/540≈10,93%. Modele prognozują wzrost odpowiednio przez około 91,10% i 89,84% sesji. Ich wysoki Recall wynika częściowo z częstego wybierania klasy wzrostowej.

F1 jest tu miarą dla klasy 1, nie średnią dla obu klas. Bazowy model ma najwyższe F1, choć nigdy nie rozpoznaje klasy 0. To dobry powód, aby pokazać Balanced Accuracy i macierz pomyłek.

Bazowy ROC-AUC około 0,46945 nie jest błędem liczenia. Bazowa ocena jest stała wewnątrz roku, ale zmienia się po corocznym dopasowaniu proporcji klas. Roczne AUC baseline wynosi 0,5; łączne AUC może być inne, ponieważ porównuje także obserwacje z różnych lat.

Roczne AUC:

| Rok | RF | XGBoost |
|---|---:|---:|
| 2022 | 0,53244 | 0,50613 |
| 2023 | 0,48507 | 0,51216 |
| 2024 | 0,46671 | 0,45752 |
| 2025 | 0,47903 | 0,46760 |
| 2026 — część roku | 0,48489 | 0,46486 |

Łączne AUC nie pokazuje jednolitej przewagi w kolejnych latach. Nie należy traktować 0,51368 jako stabilnej właściwości RF w każdym reżimie.

Oceny obu modeli skupiają się blisko 0,5; średnie są około 0,543. Nie wykonano badania kalibracji. Wartości predict_proba należy opisywać jako prognozowane oceny/prawdopodobieństwa modelu, bez deklaracji, że np. score=0,60 zostało potwierdzone jako rzeczywista 60-procentowa szansa wzrostu.

## 11. Strategia i koszty

Przy score>=0,5 strategia ma ekspozycję długą równą 1. Przy score<0,5 ma gotówkę, pozycję 0. Nie otwiera krótkiej pozycji.

Zwrot wykonania:
R_exec_t = O_(t+2) / O_(t+1) - 1.

Zwrot okresu przed ewentualną końcową likwidacją:
u_t = a_t R_exec_t - c |a_t-a_(t-1)|.

Kapitał:
V_next = V_previous (1+u_t).

Kapitał początkowy wynosi 10000 jednostek umownych. Początkowa pozycja to gotówka. Koszt główny jednej strony wynosi 0,0005, czyli 0,05% lub 5 punktów bazowych.

Koszt pojawia się przy wejściu lub wyjściu, nie każdego dnia utrzymywania pozycji. Jeśli kolejne sygnały nadal wskazują pozycję 1, ekspozycja jest utrzymywana i nie nalicza się ponownego wejścia.

Na końcu testu otwarta pozycja jest zamykana i naliczany jest dodatkowy koszt. Buy & Hold ma koszt początkowego wejścia i końcowego wyjścia. Gotówka nie jest oprocentowana. Stopa wolna od ryzyka w Sharpe wynosi 0.

To uproszczone rozliczenie kosztu jako części kapitału, a nie szczegółowy model liczby jednostek aktywa i rozliczeń brokera. ^NDX jest indeksem, a wyniki przedstawiają hipotetyczną ekspozycję na jego poziomy. Nie są gotowym wynikiem handlu ETF, futures lub CFD. Nie modeluje się konkretnego spreadu, poślizgu, finansowania, podatków ani ograniczeń egzekucji.

Pierwsze wykonanie: 2022-01-04.
Ostatnie zakończenie okresu: 2026-10-02.
Łącznie: 1190 kompletnych okresów.

## 12. Wyniki strategii

Przy 5 punktach bazowych na stronę:

| Miara | RF | XGBoost | Buy & Hold | Gotówka |
|---|---:|---:|---:|---:|
| Zwrot całkowity netto | 107,66% | 115,00% | 86,74% | 0,00% |
| Kapitał końcowy | 20765,96 | 21500,33 | 18673,98 | 10000,00 |
| CAGR | 16,66% | 17,52% | 14,08% | 0,00% |
| Annualizowana zmienność | 22,01% | 21,76% | 23,40% | 0,00% |
| Przybliżony roczny Sharpe, rf=0 | 0,813 | 0,854 | 0,682 | niezdefiniowany |
| Maksymalne obsunięcie | 24,37% | 24,37% | 36,56% | 0,00% |
| Udział okresów z ekspozycją | 91,09% | 89,83% | 100,00% | 0,00% |
| Liczba wejść | 58 | 66 | 1 | 0 |
| Liczba wyjść z końcowym zamknięciem | 58 | 66 | 1 | 0 |

Zwrot 115,00% jest wynikiem całego okresu, a nie jednego roku. Miara CAGR odpowiada średniemu geometrycznemu tempu wzrostu przy rzeczywistym czasie kalendarzowym.

Sharpe jest przeskalowany przez sqrt(252). To przybliżenie, które nie koryguje autokorelacji. Dla gotówki przy zerowej zmienności jest niezdefiniowany, nie równy zero.

Maksymalne obsunięcie liczy się względem dotychczasowego maksimum kapitału, z uwzględnieniem V0. Korzysta z wartości na granicach okresów otwarcie–otwarcie, nie ze wszystkich wahań śródsesyjnych. Nie jest miarą największej możliwej przyszłej straty.

RF i XGBoost mają takie samo zaokrąglone MDD. W obu przypadkach szczyt i dołek tego obsunięcia wypadają odpowiednio 2025-02-18 oraz 2025-04-07. Samo podobieństwo MDD nie świadczy o błędzie. W Buy & Hold największe obsunięcie wystąpiło do 2022-10-13, względem początku badania.

Kluczowy wniosek: XGBoost uzyskał mniejszą Accuracy niż RF, a wyższy zwrot strategii. Accuracy nie uwzględnia wielkości unikniętych strat, pominiętych zysków, kosztów i kapitalizacji. Dodatkowo etykieta i zwrot transakcyjny dotyczą różnych okresów.

## 13. Skąd bierze się przewaga: analiza lat

Poniższa tabela została dodatkowo obliczona podczas przeglądu z zapisanych net_return. Okresy przypisano do roku według exit_date, czyli daty kończącej zwrot. To nie jest tabela standardowych zmian indeksu między ostatnimi zamknięciami lat. Nie zakłada się sztucznego zamykania i otwierania wszystkich pozycji na przełomie roku. 2022 i 2026 obejmują tylko dostępne części eksperymentu.

| Rok | RF | XGBoost | Buy & Hold |
|---|---:|---:|---:|
| 2022 — od początku wykonania | -18,08% | -17,96% | -34,42% |
| 2023 | 57,54% | 55,81% | 55,99% |
| 2024 | 21,24% | 20,69% | 25,76% |
| 2025 | 17,91% | 18,61% | 19,80% |
| 2026 — do 2 października | 12,55% | 17,50% | 21,16% |

W 2022 modele ograniczyły straty wobec ciągłej ekspozycji. W 2023 RF nieznacznie przewyższył benchmark, a XGBoost był nieznacznie niżej. W 2024, 2025 i dostępnej części 2026 obie strategie uzyskały niższy zwrot niż Buy & Hold.

Dla opisowego podokresu obejmującego zwroty kończące się od początku 2023 r. do końca badania skumulowane wyniki wynoszą:
- RF około 153,49%;
- XGBoost około 162,06%;
- Buy & Hold około 184,74%.

To dekompozycja obecnego testu, nie nowy niezależny test. Pokazuje, że większy kapitał zachowany w 2022 r. miał duże znaczenie dla późniejszego końcowego poziomu kapitału. Nie wolno dodawać rocznych stóp zwrotu, aby uzyskać wynik całkowity; trzeba mnożyć czynniki 1+R.

W pracy warto rozróżnić:
1. przewagę końcowej stopy zwrotu w całym okresie;
2. stabilną przewagę w kolejnych podokresach;
3. zdolność ograniczania strat w spadkach;
4. koszt pozostawania poza rynkiem podczas wzrostów.

Obecne wyniki wspierają punkt 1 w przyjętych założeniach oraz wskazują na znaczenie punktu 3 w 2022 r. Nie potwierdzają punktu 2.

## 14. Wrażliwość na koszty

| Koszt jednej strony | RF: zwrot całkowity | XGBoost: zwrot całkowity | Buy & Hold: zwrot całkowity |
|---|---:|---:|---:|
| 0 pb | 120,06% | 129,67% | 86,93% |
| 5 pb | 107,66% | 115,00% | 86,74% |
| 10 pb | 95,96% | 101,26% | 86,55% |

Modele mają więcej zmian pozycji, więc wzrost kosztu pogarsza ich wyniki silniej niż Buy & Hold. Przy podwojeniu kosztu z 5 do 10 pb RF traci około 11,70 punktu procentowego wyniku całkowitego, a XGBoost około 13,74 punktu.

W trzech sprawdzonych wariantach całkowity zwrot obu modeli pozostaje wyższy niż Buy & Hold. Nie jest to dowód odporności na dowolny koszt. Nie wyznaczono granicznego kosztu przewagi ani nie odwzorowano wszystkich kosztów konkretnego instrumentu.

Nie należy dobierać głównego kosztu po to, aby uzyskać korzystny wynik. Analiza wrażliwości ma pokazać konsekwencje przyjętego założenia.

## 15. Co ujednolicić w teorii i opisie implementacji

| Temat | Jak powinien odpowiadać obecnemu kodowi |
|---|---|
| Rodzaj zadania | Klasyfikacja kierunku następnej zmiany zamknięcie–zamknięcie |
| Częstotliwość | Dane dzienne |
| Wektor wejściowy | 5 logarytmicznych zwrotów, zmienność z 20 sesji, RSI14, ROC10, względny MACD i histogram |
| Symbol długości okna | Oddzielić liczbę opóźnień 5 od długości okna zmienności 20 |
| Momentum | Obliczany, ale surowe momentum nie trafia do modelu |
| MACD | Model używa wersji podzielonych przez bieżące zamknięcie |
| Random Forest | Średnia ocen prawdopodobieństwa drzew, następnie próg |
| Walk-forward | Roczne przeuczenie i codzienne prognozy |
| Test | Zamrożone hiperparametry, ale coroczne aktualizacje modelu na już poznanej historii |
| Hiperparametry | Ograniczony wybór spośród dwóch wariantów każdej rodziny, według LogLoss |
| Klasa 0 | Spadek i brak zmiany |
| Strategia | Pozycja długa/gotówka, bez krótkiej sprzedaży |
| Wykonanie | Otwarcie następnej sesji do kolejnego otwarcia |
| Koszty | Za zmianę ekspozycji, z końcowym zamknięciem |
| Rynek | Hipotetyczna ekspozycja na indeks |
| Statystyki | Wskazać definicję skośności i nadmiaru kurtozy |
| Annualizacja | Przybliżona konwencja sqrt(252) |
| Wyniki | Oddzielić jakość klasyfikacji od jakości strategii |

Szczególnie warto sprawdzić opis RF i walk-forward w tekście pracy, bo dostępna prezentacja zawiera uproszczone twarde głosowanie oraz schemat sugerujący uczenie w każdym kroku. W pracy praktycznej opis powinien odpowiadać faktycznie wykonanej procedurze.

## 16. Ograniczenia i sensowne dalsze badania

Ograniczenia, które warto jawnie opisać:
- jeden indeks i jeden dostawca danych;
- skończona historia, brak niezależnego drugiego rynku;
- test sekwencyjny z pięcioma rocznymi dopasowaniami, a nie wiele niezależnych eksperymentów;
- niewielki zbiór kandydatów i brak dowodu globalnej optymalności;
- brak testu istotności przewagi oraz przedziałów ufności dla kluczowych różnic;
- niska jakość rozpoznawania klasy niewzrostowej;
- różnica między okresem etykiety a okresem wyniku strategii;
- niezweryfikowana kalibracja ocen;
- uproszczone koszty i wykonanie;
- brak oprocentowania gotówki;
- brak konkretnego instrumentu inwestycyjnego;
- silna zależność wniosku ekonomicznego od podokresu;
- brak analizy wrażliwości na termin rozpoczęcia;
- brak analizy znaczenia poszczególnych cech.

Możliwe dalsze badania, od najbardziej związanych z obecnymi wnioskami:
1. Przedziały ufności lub bootstrap blokowy dla różnic między strategiami, z uwzględnieniem zależności czasowych.
2. Porównanie różnych okresów początku i test na nowej, niewykorzystanej historii.
3. Wyjaśnienie wpływu cech, np. metodą permutacji zastosowaną zgodnie z chronologią i ze świadomością zależności między wskaźnikami.
4. Sprawdzenie kalibracji i rozkładu ocen.
5. Osobny eksperyment z etykietą lepiej dopasowaną do okresu wykonania, z poprawioną datą dostępności etykiety.
6. Z góry ustalone porównanie rocznej i częstszej aktualizacji oraz okna rozszerzającego się i przesuwnego.
7. Test na konkretnym instrumencie wraz z odpowiednimi kosztami i zasadami wykonania.
8. Porównanie z prostą dodatkową regułą techniczną, jeżeli mieści się to w zakresie pracy.

Nie trzeba dodawać wszystkich tych rozszerzeń, aby praca była wartościowa. Przejrzysta analiza obecnych wyników ma większe znaczenie niż samo zwiększenie liczby modeli. Każde strojenie po obejrzeniu testu wymaga potraktowania obecnego okresu jako wykorzystanego materiału, a końcowej oceny na innych danych.

## 17. Jak pokazywać kod: listingi zamiast zdjęć edytora

Zalecane są krótkie listingi tekstowe, wzory, pseudokod i schematy. Zdjęcia kodu z VS Code lub notebooka zwykle zajmują dużo miejsca i trudniej je czytać, kopiować, wyszukiwać i odwoływać się do numerów wierszy.

W przesłanych wytycznych dla kierunku Informatyka przewidziano m.in. spis listingów. Nie znaleziono wymogu zamieszczania zdjęć kodu. Dokument dotyczy Informatyki; nie potwierdza sam w sobie wszystkich formalnych wymagań dla Matematyki stosowanej.

W głównej części wystarczą zwykle 3–4 celowo wybrane fragmenty:
- definicja etykiety i zwrotu wykonania;
- wybór danych treningowych według czasu dostępności etykiety;
- reguła pozycji i kosztów;
- ewentualnie lista cech lub fragment procedury walidacyjnej.

Nie jest potrzebne zdjęcie importów, całego pliku main.py ani wielu podobnych komórek notebooka. Pełny kod najlepiej dołączyć jako pliki źródłowe lub załącznik zgodnie z wymaganiami promotora. Repozytorium jest wygodnym dodatkiem, ale nie powinno być jedyną formą dostępu do wersji odpowiadającej pracy.

Każdy listing powinien:
- mieć numer i opisowy podpis;
- być przywołany w tekście;
- być dostatecznie krótki, aby dało się wyjaśnić jego rolę;
- odpowiadać rzeczywiście używanej wersji kodu;
- mieć podaną datę/wersję pliku lub jednoznaczne powiązanie z dołączonym kodem;
- mieć opis wyjaśniający przyczynę zastosowania rozwiązania i jego znaczenie.

Przykład w LaTeX:

~~~latex
% W preambule:
\usepackage{listings}
\lstset{
  basicstyle=\ttfamily\small,
  numbers=left,
  numberstyle=\tiny,
  breaklines=true,
  frame=single
}

% W treści:
Etykietę oraz zwrot okresu wykonania wyznaczono
zgodnie z listingiem~\ref{lst:etykieta}.

\begin{lstlisting}[
  language=Python,
  caption={Wyznaczenie etykiety i zwrotu okresu wykonania},
  label={lst:etykieta}
]
df["target_return"] = df.Close.shift(-1) / df.Close - 1
df["target"] = (df.target_return > 0).astype("Int64").where(
    df.target_return.notna()
)
df["execution_return"] = df.Open.shift(-2) / df.Open.shift(-1) - 1
\end{lstlisting}
~~~

Opis pod listingiem powinien wyjaśniać, że shift(-1) i shift(-2) służą wyłącznie zbudowaniu przyszłych wyników do późniejszej oceny. Te kolumny nie należą do zbioru cech. W innym fragmencie warto pokazać jawny wybór FEATURE_COLUMNS i warunek label_date<=asof.

Pseudokod procedury można przedstawić prościej od kodu:
1. Wczytaj i sprawdź zapisane notowania.
2. Zbuduj cechy z bieżących i wcześniejszych sesji.
3. Dla każdego kandydata wykonaj walidację z rocznym uczeniem.
4. Wybierz ustawienia o najmniejszym walidacyjnym LogLoss.
5. Zamroź ustawienia.
6. Wykonaj sekwencyjny test z rocznym dopasowaniem.
7. Oblicz miary klasyfikacji.
8. Przelicz sygnały na pozycje, koszty i kapitał.
9. Porównaj z benchmarkami i sprawdź koszty oraz podokresy.

## 18. Co pokazać na rysunkach i w tabelach

| Materiał | Co wyjaśnia | Status |
|---|---|---|
| Tabela jakości i zakresu danych | Na czym przeprowadzono badanie | Dane są zapisane |
| Wykres poziomu indeksu | Długookresowy przebieg i zmiany warunków | Istnieje |
| Histogram logarytmicznych zwrotów | Kształt rozkładu i duże zmiany | Istnieje |
| ACF zwrotów oraz ich modułów | Różnica między zależnością kierunku i skali zmian | Istnieje |
| Tabela testu ADF | Weryfikacja hipotezy pierwiastka jednostkowego | Istnieje |
| Tabela cech i ustawień | Odtwarzalność metod | Można opracować z konfiguracji |
| Tabela metryk klasyfikacji | RF i XGBoost wobec modelu bazowego | Istnieje |
| Macierze pomyłek | Które typy zmian są rozpoznawane | TN/FP/FN/TP zapisano; grafiki nie powstają automatycznie |
| Krzywe kapitału i obsunięcia | Wynik ekonomiczny i ryzyko | Istnieją |
| Tabela roczna | Zależność przewagi od podokresu | Dodatkowo wyliczona w przeglądzie |
| Tabela wrażliwości na koszty | Znaczenie liczby zmian pozycji | Istnieje |

Przed wstawieniem wykresów do pracy warto ujednolicić nazwy legend: np. „Random Forest”, „XGBoost”, „Kup i trzymaj”, „Gotówka”. Na obecnym wykresie strategii legenda zawiera techniczne nazwy random_forest, buy_and_hold i cash. Przy ACF lepiej użyć całkowitych opóźnień na osi. To korekty prezentacji, a nie wyników.

Zamiast zrzutu tabeli z notebooka lepiej wstawić normalną tabelę LaTeX. Wykresy warto eksportować do PDF lub innego formatu zachowującego czytelność. Trzeba podać okres, jednostki, założenia kosztowe i źródło danych.

## 19. Proponowany układ części praktycznej

1. Dane i środowisko badawcze: źródło, zakres, częstotliwość, wersje bibliotek i kontrola jakości.
2. Analiza szeregu: stopy zwrotu, statystyki, ADF i ACF.
3. Przygotowanie zadania klasyfikacji: cechy, etykieta, dostępność informacji, pominięcie rozgrzewki.
4. Schemat eksperymentu: podział chronologiczny, harmonogram uczenia, kandydaci, LogLoss i model bazowy.
5. Założenia strategii: wykonanie, koszty, kapitał i benchmarki.
6. Wyniki: klasyfikacja, strategie, ryzyko, wyniki roczne i wrażliwość na koszty.
7. Dyskusja: słaba przewaga predykcyjna, znaczenie 2022 r., rozbieżność trafności i zwrotu, ograniczenia.
8. Podsumowanie odnoszące wyniki do celu pracy.

Teoria powinna wyjaśniać definicje i algorytmy. Część praktyczna powinna mówić, jakie wartości przyjęto, dlaczego i co z tego wynikło. Nie trzeba ponownie przepisywać całych definicji RF, RSI i XGBoost w obu częściach.

## 20. Wnioski, które można rozwinąć własnymi słowami

Poniższe punkty są materiałem merytorycznym do samodzielnego opisu, nie gotowym potwierdzeniem ogólnej skuteczności metod.

1. Zastosowanie logarytmicznych stóp zwrotu ogranicza wpływ zmieniającego się poziomu indeksu na opis dziennych zmian. Nie usuwa jednak skupiania się zmienności.
2. Brak pierwiastka jednostkowego w teście dla logarytmicznych zwrotów nie oznacza pełnej niezmienności ich własności w czasie.
3. Zależność modułów zwrotów jest znacznie silniejsza od zależności samych zwrotów. Historia może opisywać zmienność wyraźniej niż kierunek.
4. Modele często wybierają klasę wzrostową. Dlatego trafność nieco powyżej 50% trzeba odnosić do modelu większościowego.
5. Przewaga RF w Accuracy nad modelem bazowym wynosi tylko dwie prognozy. To za mało, aby bez analizy niepewności mówić o mocnym wyniku predykcyjnym.
6. Bardziej złożony XGBoost nie okazał się lepszy w każdej miarze. W badanych wariantach RF miał niższy testowy LogLoss i wyższe AUC.
7. XGBoost osiągnął wyższą stopę zwrotu strategii pomimo słabszej Accuracy. Jakość decyzji ekonomicznych zależy także od rozmiaru zmian i czasu ekspozycji.
8. W całym przyjętym okresie strategie modeli miały wyższy zwrot i niższe MDD niż Buy & Hold.
9. Przewaga całkowita nie była stabilna rok po roku. Ważną rolę odegrało ograniczenie strat w 2022 r.
10. Po 2022 r. opisowy skumulowany wynik Buy & Hold przewyższał obie strategie. Utrzymywanie gotówki ogranicza także udział w późniejszych wzrostach.
11. Większa liczba zmian pozycji zwiększa znaczenie kosztów. Analiza bez kosztów zawyża wynik względem przyjętego wariantu kosztowego.
12. Wnioski dotyczą konkretnego indeksu, danych, horyzontu, cech, reguły wykonania i ograniczonego zestawu ustawień.
13. Odtwarzalność, jawna chronologia i opis ograniczeń są istotnymi wynikami inżynierskimi nawet wtedy, gdy przewaga klasyfikacyjna jest niewielka.
14. Rzetelnym zakończeniem pracy jest opis tego, co uzyskano, a nie próba wykazania za wszelką cenę, że uczenie maszynowe zawsze przewyższa prosty benchmark.

## Źródła i materiały przeglądu

Materiały projektu: nasdaq100/README.md, config.json, main.py, src/*.py, tests/test_pipeline.py, notebooks/*.ipynb oraz wyniki w results/prepared, results/validation, results/test i manifest_all.json. Wyniki liczbowe pochodzą z tych plików i niezależnego przeliczenia opisanego powyżej.

Materiały tekstowe: dostępna wersja prezentacja_nasdaq100.tex oraz przesłane fragmenty pracy.

[Wytyczne_prace_dyplomowe_Informatyka.pdf](https://chatgpt.com/library?file_id=libfile_85e8a136767c8191b9b3c2e49a0f973b&account_id=personal), w szczególności strony 5, 11 i 12.

Dokumentacja implementacji:
- [RandomForestClassifier](https://scikit-learn.org/1.7/modules/generated/sklearn.ensemble.RandomForestClassifier.html) — agregacja prawdopodobieństw drzew; sprawdzono również docstring zainstalowanej wersji 1.7.2.
- [DummyClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.dummy.DummyClassifier.html) — znaczenie strategy="prior".
- [statsmodels.adfuller](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.adfuller.html) — hipoteza zerowa i warianty testu.
- [XGBoost: parametry](https://xgboost.readthedocs.io/en/stable/parameter.html) — interpretacja regularyzacji i parametrów modelu.

Wersje z pierwotnego i odtworzonego eksperymentu: Python 3.12; numpy 2.2.5, pandas 2.3.3, scikit-learn 1.7.2, xgboost 3.1.2, statsmodels 0.14.6, matplotlib 3.10.1. requirements.txt podaje również yfinance 1.2.0; biblioteka pobierania nie była potrzebna do ponownego wykonania obliczeń z zapisanego CSV.

