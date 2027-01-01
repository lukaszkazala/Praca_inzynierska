# Wyniki końcowego testu

Ustawienia wybrano na walidacji, przed oceną testu.

| Model | Accuracy | ROC-AUC | LogLoss |
|---|---:|---:|---:|
| random_forest | 0.5483 | 0.5137 | 0.6884 |
| xgboost | 0.5441 | 0.5015 | 0.6904 |
| majority | 0.5466 | 0.4695 | 0.6891 |

| Strategia | Zwrot netto | Maksymalne obsunięcie |
|---|---:|---:|
| random_forest | 107.66% | 24.37% |
| xgboost | 115.00% | 24.37% |
| buy_and_hold | 86.74% | 36.56% |
| cash | 0.00% | 0.00% |

Koszt zmiany pozycji: 0.0005.
Uwzględniono wejście i końcowe zamknięcie pozycji. Gotówka nie jest oprocentowana.
Klasyfikacja i wykonanie dotyczą różnych okresów; ostatnie niepełne wykonanie pominięto.
To badanie hipotetycznej ekspozycji na indeks, a nie wynik transakcji na rzeczywistym instrumencie.
