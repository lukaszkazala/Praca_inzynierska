# NASDAQ-100: Random Forest i XGBoost

Projekt do części eksperymentalnej pracy Łukasza Kazały. Kod korzysta z funkcji, bez własnych klas modeli. Klasy bibliotek scikit-learn i XGBoost są gotowymi implementacjami algorytmów.

## Uruchomienie

W terminalu otwartym w katalogu projektu:

```powershell
python -m pip install -r requirements.txt
python -X utf8 -m unittest discover -s tests -v
python -X utf8 main.py --stage prepare
python -X utf8 main.py --stage validate
python -X utf8 main.py --stage test
```

Cały eksperyment można też wykonać poleceniem `python -X utf8 main.py`. Domyślnie odczytywane są zapisane dane, bez połączenia z Yahoo. Ścieżki domyślne są wyznaczane względem `main.py`, więc uruchomienie ze wskazaniem pełnej ścieżki do skryptu również działa.

Inny katalog wyników: `python -X utf8 main.py --output results_repeat`. Ponowne uruchomienie w tym samym katalogu zastępuje poprzednie wyniki. Nie należy wybierać ustawień na podstawie końcowego testu.

Wersje bibliotek w `requirements.txt` odpowiadają środowisku, w którym wykonano dołączone obliczenia. Użyto Pythona 3.12.

## Pliki

| Plik | Odpowiedzialność |
|---|---|
| `src/data.py` | Pobieranie, odczyt, walidacja i zapis danych |
| `src/analysis.py` | Zwroty, momenty empiryczne, ADF i ACF |
| `src/features.py` | Dziesięć cech, etykieta i daty przyszłych wyników |
| `src/models.py` | Budowanie modeli, roczna walidacja walk-forward i miary klasyfikacji |
| `src/backtest.py` | Pozycje, koszty, kapitał i miary strategii |
| `main.py` | Kolejne etapy eksperymentu i zapis wyników |
| `config.json` | Okresy, kandydaci, próg, koszty i ziarno losowania |
| `notebooks/01_data.ipynb` | Czytelny przegląd danych; bez pobierania przy każdym uruchomieniu |
| `notebooks/02_results.ipynb` | Odczyt zapisanych wyników eksperymentu |
| `tests/test_pipeline.py` | Testy danych, braku informacji z przyszłości i rozliczeń |

## Zbiór wejściowy

Źródło według pierwotnego notebooka: Yahoo Finance przez yfinance, symbol `^NDX`, interwał `1d`, `auto_adjust=False`, zakres pobierania od `2000-01-01` do wyłączonej daty `2026-10-05`. Zachowano oryginalny CSV bez zmian: 6728 sesji od 2000-01-03 do 2026-10-02. Nie odtwarzano ani nie zgadywano pierwotnego dnia pobrania.

SHA-256 pliku wejściowego:

```text
500509bc9d112dd816ec92c154328ae91051c4c9153da088423780aab2474acb
```

Loader obsługuje obecny dwupoziomowy nagłówek Yahoo i płaski CSV. Odrzuca puste zbiory, błędne daty, duplikaty, nieuporządkowane daty, brakujące lub nieskończone wartości, niedodatnie ceny, niespójne OHLC i ujemny wolumen. Nie uzupełnia cen ani nie tworzy sztucznych sesji. Kontrola nie zastępuje niezależnego porównania wszystkich dat z historycznym kalendarzem giełdy ani sprawdzenia dostawcy danych.

Pusty plik godzinowy z poprzedniego projektu nie jest wejściem tego eksperymentu. Funkcje pobierania godzinowego i pięciominutowego pozostawiono jako osobne narzędzia. Nie zapisują niczego automatycznie, a pusta odpowiedź powoduje błąd.

## Cechy i statystyki

Po zamknięciu sesji t model otrzymuje:

- pięć zwrotów logarytmicznych: r_t, r_(t-1), ..., r_(t-4);
- odchylenie standardowe ostatnich 20 zwrotów, z mianownikiem n-1;
- RSI(14) w skali od 0 do 100;
- ROC(10) w procentach;
- MACD(12,26) podzielony przez bieżące zamknięcie;
- histogram MACD(12,26,9) podzielony przez bieżące zamknięcie.

RSI używa wygładzania Wildera i startuje od średnich z pierwszych 14 zmian. Dla całkowicie płaskiego szeregu przyjęto RSI=50. EMA startuje od średniej z pierwszych n dostępnych wartości, potem stosuje wagę 2/(n+1). Linia sygnału startuje od dziewięciu dostępnych wartości MACD. Pierwszy pełny wektor cech powstaje w wierszu o indeksie pozycyjnym 33. Nie stosuje się skalowania dopasowywanego na całej próbie.

W tabeli przechowywane są też surowe MACD, linia sygnału, histogram i momentum(10), ale model dostaje wyłącznie jawną listę `FEATURE_COLUMNS`. Kolumny przyszłych wyników nigdy nie są cechami.

Skośność i nadmiar kurtozy obliczono z momentów empirycznych z mianownikiem n, zgodnie z prezentacją. Wariancja i odchylenie standardowe mają mianownik n-1. To świadomie odróżnia te wyniki od domyślnych skorygowanych estymatorów pandas. ADF ma stałą, nie ma trendu i dobiera liczbę opóźnień według AIC. Raportowane numeryczne p=0 nie oznacza matematycznie zerowego prawdopodobieństwa. Nieodrzucenie hipotezy zerowej nie jest dowodem stacjonarności.

## Etykieta i dostępność informacji

Etykieta `target` to 1, gdy C_(t+1)/C_t - 1 > 0, oraz 0 w przeciwnym przypadku. Brak zmiany należy do klasy 0. `label_date` to sesja t+1. Ostatnia nieznana etykieta pozostaje pusta; nie jest zamieniana na 0.

Model jest dopasowywany po zamknięciu pierwszej sesji każdego roku ocenianego okresu i generuje prognozy dla kolejnych sesji tego roku. Przy dopasowaniu w dniu t używa tylko wierszy o dacie cech wcześniejszej niż t i dacie poznania etykiety nie późniejszej niż t. Wtedy y_(t-1) jest już znane. Ziarno losowania wynosi 42, a minimalny trening obejmuje 504 przykłady i obie klasy.

To walk-forward z rocznym przeuczeniem, a nie codzienne ponowne uczenie. Częstotliwość należy tak samo opisać w pracy. Roczna aktualizacja została ustalona przed testem.

## Walidacja, wybór ustawień i test

- Walidacja: daty sygnałów od 2018-01-01 do 2021-12-31, z oceną wyłącznie etykiet poznanych do końca tego okresu.
- Dwa z góry zapisane warianty każdego modelu. Wygrywa najmniejszy łączny LogLoss na prognozach walidacyjnych. Nie dobiera się ziarna losowania, cech, progu ani kosztów na teście.
- Próg decyzji pozostaje równy 0.5; przy remisie prognozowana jest klasa 1.
- Końcowy test: sygnały od 2022-01-01 do 2026-10-02 z już znanymi etykietami. Parametry są zamrożone; model jest nadal przeuczany według wcześniej ustalonego rocznego harmonogramu. W kolejnych latach może uczyć się na wcześniejszych, już poznanych etykietach okresu testowego. Nie jest to model zamrożony na koniec 2021 roku.
- Bazowy model zwraca udziały klas z aktualnego treningu. Klasa przewidywana przy progu 0.5 jest klasą większościową; jego LogLoss i Brier Score wykorzystują udziały klas.

Wynik walidacyjny zwycięskiego wariantu uczestniczył w wyborze ustawień, więc nie jest niezależną końcową oceną. Nie użyto OOB ani losowego mieszania sesji jako oceny jakości przyszłych prognoz.

`selection.json` zapisuje parametry przed testem. Dane, konfiguracja i kod otrzymują wspólny identyfikator SHA-256; etap `test` odrzuci wybór po zmianie któregokolwiek z nich. Manifest zapisuje również wersje bibliotek. Te mechanizmy służą odtwarzalności, nie zastępują uczciwego protokołu badania.

Random Forest wykorzystuje średnią prawdopodobieństw z drzew (`predict_proba`), a nie sam udział ich twardych głosów. Ten opis należy uwzględnić w teorii. Dodatnia ocena XGBoost pochodzi z funkcji logistycznej. W obu przypadkach ocena modelu nie jest automatycznie potwierdzonym, skalibrowanym prawdopodobieństwem rynkowym.

## Strategia i koszty

Sygnał powstaje po zamknięciu t. Pozycja a_t = 1 dla oceny co najmniej 0.5, w przeciwnym przypadku a_t = 0. Wykonanie następuje na otwarciu t+1, a okres kończy się na otwarciu t+2:

```text
R_exec_t = O_(t+2) / O_(t+1) - 1
u_t = a_t * R_exec_t - c * abs(a_t - a_(t-1))
V_next = V_previous * (1 + u_t)
```

Zastosowano uproszczony model kosztu z prezentacji, liczony jako część kapitału na początku okresu. Nie jest to szczegółowy model liczby jednostek instrumentu, depozytu ani rozliczeń brokera. Początkowa pozycja to gotówka, a kapitał wynosi 10000 jednostek umownych. Na końcu testu otwarta pozycja jest likwidowana i pobierany jest dodatkowy koszt c od końcowego kapitału. Buy & Hold ponosi koszt wejścia i końcowego wyjścia w tych samych terminach co strategie modeli. Oprocentowanie gotówki i stopa wolna od ryzyka w Sharpe wynoszą umownie 0.

Główny koszt jednej strony wynosi 0.0005, czyli 5 punktów bazowych (0.05%). To założenie eksperymentalne, a nie zweryfikowany koszt konkretnego instrumentu. Analiza wrażliwości obejmuje 0, 5 i 10 punktów bazowych na stronę, bez ponownego strojenia modeli.

Etykieta między zamknięciami i wynik między otwarciami dotyczą różnych okresów. Klasyfikacja kończy się jedną sesję sygnałową później niż kompletny backtest, bo do transakcji potrzeba dwóch przyszłych otwarć. Brakującego zwrotu nie zastępuje się zerem. Porównywane strategie mają identyczne okresy wykonania.

^NDX jest indeksem. Wyniki przedstawiają hipotetyczną ekspozycję na jego poziomy, nie transakcje na ETF, futures lub CFD. Nie dodawano innego instrumentu ani danych walutowych. Wnioski o osiągalnej stopie zwrotu na realnym rachunku wymagałyby osobnego badania.

Maksymalne obsunięcie uwzględnia kapitał początkowy. CAGR wykorzystuje rzeczywisty odstęp kalendarzowy między pierwszym a ostatnim otwarciem wykonania. Roczna zmienność i przybliżony Sharpe są przeskalowane przez pierwiastek z 252; ta konwencja nie koryguje autokorelacji. Zapisany jest również Sharpe dla pojedynczego okresu. Dla zerowej zmienności Sharpe jest niezdefiniowany.

## Wyniki

`results/prepared/` zawiera czysty CSV, tabelę cech i wyników przyszłych, raport jakości, statystyki opisowe, ADF, ACF i wykres danych. Tabela cech zawiera jawnie przyszłe kolumny do oceny, dlatego do uczenia należy przekazywać tylko `FEATURE_COLUMNS`.

`results/validation/` zawiera wyniki wszystkich kandydatów, wybór parametrów, prognozy zwycięzców i modelu bazowego, miary łączne i roczne.

`results/test/` zawiera prognozy z datami treningu, macierz pomyłek w postaci TN/FP/FN/TP, Accuracy, Balanced Accuracy, Precision, Recall, F1, ROC-AUC, LogLoss i Brier Score. Dzienniki strategii pozwalają prześledzić każdą pozycję, datę wykonania, koszt i zmianę kapitału. Są też miary strategii, analiza kosztów, krzywe kapitału i krótkie `SUMMARY.md`.

Główne ograniczenia: jeden dostawca danych, mała z góry ograniczona liczba ustawień, roczne przeuczenie, hipotetyczne wykonanie na poziomach indeksu, uproszczone koszty i brak testu istotności przewagi. Wynik ujemny albo gorszy od benchmarku pozostaje wynikiem badania. Dalsze pomysły po obejrzeniu testu wymagają nowego, niewykorzystanego okresu oceny.

## Dokumentacja implementacji

- https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html
- https://scikit-learn.org/stable/modules/generated/sklearn.dummy.DummyClassifier.html
- https://xgboost.readthedocs.io/en/stable/python/python_api.html
- https://ranaroussi.github.io/yfinance/reference/api/yfinance.download.html
- https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.adfuller.html
