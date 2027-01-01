# Pełny skrypt prezentacji NASDAQ-100 — tekst, wzory i oznaczenia

Skrypt odpowiada obecnej prezentacji z 31 slajdami, łącznie z bibliografią. Teksty w cytatach są przeznaczone do powiedzenia. Tabele oznaczeń, przykłady pomocnicze i dodatkowe rozwinięcia dowodów są notatkami do nauki. Dopiski „Wskaż” służą jako podpowiedzi podczas ćwiczenia.

Omówienie wszystkich slajdów według podanego planu zajmuje około 17 minut i 40 sekund. Z krótkimi odpowiedziami na trzy pytania końcowe daje to około 19 minut. To orientacyjny czas: przećwicz tekst na głos ze stoperem i zostaw chwilę na wskazywanie wzorów.

Jeżeli masz tylko 15 minut, po slajdzie 22 użyj przycisku „Przejdź do pytań”. Slajdy 23–28 są dodatkiem i możesz zostawić je do dyskusji. Przejście przez pozostałe slajdy zajmuje według planu około 14 minut i 55 sekund, bez odpowiedzi na pytania.

Przy wzorach wyjaśniaj najpierw, co obliczają, następnie najważniejsze symbole i na końcu wniosek. Przy dowodzie wskaż krok, który prowadzi do wyniku. Przykłady liczbowe na slajdach są przykładami obliczeń; skrypt nie przedstawia ich jako wyników badania NASDAQ-100.

## Jak korzystać ze skryptu

- **Tekst do powiedzenia**: wypowiedź na wystąpienie trwające około 15–20 minut.
- **Wskaż**: podpowiedź, na jaki fragment slajdu zwrócić uwagę.
- **Wzór i oznaczenia — notatki do nauki**: pełne wyjaśnienia do przygotowania i odpowiedzi na pytania. Omówienie wszystkich tych notatek na głos wymagałoby dodatkowego czasu.
- **Czytanie wzoru**: prosty sposób powiedzenia, co obliczamy.
- **Dowód do zrozumienia**: pomoc w wyjaśnieniu najważniejszego kroku rachunku.

## Podstawowe znaki

| Znak | Jak czytać i co oznacza |
|---|---|
| $=$ | Równa się: obie strony mają tę samą wartość. |
| $\approx$ | W przybliżeniu: wartości są zbliżone. |
| $>,<$ | Większe od, mniejsze od. |
| $\ge,\le$ | Większe lub równe, mniejsze lub równe. |
| $\ne$ | Różne od. |
| $\in$ | Należy do danego zbioru. |
| $\{0,1\}$ | Zbiór dopuszczający tylko 0 i 1. |
| $\sum$ | Suma kolejnych składników; dolny i górny indeks określają zakres. |
| $\max$ | Największa z rozpatrywanych wartości. |
| $\lvert x\rvert$ | Wartość bezwzględna liczby, np. moduł -3 wynosi 3. |
| $\lvert A\rvert$ | Dla zbioru A na slajdzie o drzewach: liczba jego elementów. |
| $\sqrt{x}$ | Pierwiastek kwadratowy z x. |
| $x^2$ | X do kwadratu, czyli x razy x. |
| $\Delta$ | Duża delta: zmiana lub różnica. |
| $\widehat y$ | Y z daszkiem: tutaj prognoza; przy innych wielkościach daszek może oznaczać oszacowanie z próby. |
| $\bar r$ | R z kreską: tutaj średnia zwrotów. |
| $w^*$ | W z gwiazdką: tutaj optymalna waga. |
| $\to$ | Dąży do wskazanej wartości. |
| $\infty$ | Nieskończoność. |
| $[1]$ przy tytule | Odsyłacz do źródła bibliograficznego. |

**Indeks a potęga:** $P_{t-1}$ oznacza poziom z poprzedniej sesji; $P_t^2$ oznacza kwadrat poziomu. Indeks dolny wskazuje obserwację lub element, a indeks górny może oznaczać potęgę albo etykietę — zależnie od definicji.

**Greckie litery w wymowie:** alfa ($\alpha$), gamma ($\gamma$), delta ($\delta$), epsilon ($\varepsilon$), eta ($\eta$), lambda ($\lambda$), mi ($\mu$), ro ($\rho$), sigma ($\sigma$), tau ($\tau$), fi ($\phi$).

## Skrypt slajd po slajdzie

**Slajd 1. Strona tytułowa — 20 sekund | 0:00–0:20**

**Tekst do powiedzenia**

> Dzień dobry. Nazywam się Łukasz Kazała. Tematem mojej pracy jest wykorzystanie uczenia maszynowego do prognozowania zmian indeksu NASDAQ-100. Przedstawię podstawy matematyczne wybranych metod i sposób sprawdzenia, czy ich prognozy mogą być przydatne w strategii inwestycyjnej.

**Slajd 2. Plan prezentacji — 20 sekund | 0:20–0:40**

**Tekst do powiedzenia**

> Najpierw wyjaśnię, czym jest szereg czasowy i jak mierzymy zmiany indeksu. Następnie omówię wskaźniki oraz dwa modele uczenia maszynowego. Na końcu pokażę, jak sprawdzać prognozy i jak oceniać wynik strategii, uwzględniając koszty oraz ryzyko.

**Slajd 3. Cel i problem badawczy — 40 sekund | 0:40–1:20**

**Tekst do powiedzenia**

> Celem pracy jest porównanie lasu losowego i XGBoost w przewidywaniu, czy indeks wzrośnie na następnej sesji. Najpierw ocenię jakość prognoz. Porównam ją z prostą regułą, która zawsze wybiera najczęstszą klasę w danych uczących. Następnie sprawdzę, jaki wynik daje strategia wykorzystująca prognozy modeli. Punktem odniesienia będzie kupno na początku badanego okresu i utrzymanie pozycji do końca. Pozwoli to osobno ocenić przewidywanie kierunku oraz znaczenie tych prognoz dla kapitału.

Wskaż: dwa cele — jakość prognoz i wynik strategii.

**Slajd 4. Szereg czasowy — 35 sekund | 1:20–1:55**

**Tekst do powiedzenia**

> Szereg czasowy to kolejne obserwacje zapisane według czasu. Tutaj są to poziomy indeksu na zamknięciu kolejnych sesji. P z indeksem t oznacza wartość indeksu w sesji numer t. W tabeli widzimy najpierw 20 tysięcy punktów, później 20 tysięcy 200 i następnie 20 tysięcy 100. Kolejność pokazuje, że najpierw nastąpił wzrost, a potem spadek. Numery w nawiasach przy definicjach odsyłają do źródeł opisanych na slajdzie i w końcowej bibliografii.

Wskaż: zapis $P_1,P_2,\ldots,P_T$ oraz tabelę. $t$ to numer sesji, a $T$ liczba sesji.

**Wzór i oznaczenia — notatki do nauki**

$$
P_1,P_2,\ldots,P_T
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $P_t$ | Poziom indeksu na zamknięciu sesji t. |
| $t$ | Numer konkretnej sesji. |
| $T$ | Liczba wszystkich sesji. |
| $P_1,\ P_T$ | Pierwsza i ostatnia obserwacja. |
| $\ldots$ | Kolejne pominięte elementy szeregu. |

**Czytanie wzoru:** „P z indeksem t to poziom indeksu na koniec sesji numer t.”


**Slajd 5. Prosta stopa zwrotu — 30 sekund | 1:55–2:25**

**Tekst do powiedzenia**

> Prosta stopa zwrotu mówi, o jaką część poprzedniej wartości zmienił się indeks. Wzór wykonuje dwa działania: oblicza zmianę, a następnie dzieli ją przez poprzedni poziom. W przykładzie wzrost z 20 tysięcy do 20 tysięcy 200 oznacza 200 punktów zmiany. Po podzieleniu przez 20 tysięcy otrzymujemy jeden procent. Dodatnia wartość oznacza wzrost, a ujemna spadek.

Wskaż: licznik to zmiana, mianownik to poprzednia wartość. $0{,}01=1\%$.

**Wzór i oznaczenia — notatki do nauki**

$$
R_t=\frac{P_t-P_{t-1}}{P_{t-1}}
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $R_t$ | Prosta stopa zwrotu między poprzednim i bieżącym zamknięciem. |
| $P_t$ | Bieżący poziom zamknięcia. |
| $P_{t-1}$ | Poziom zamknięcia poprzedniej sesji. |
| $P_t-P_{t-1}$ | Zmiana poziomu indeksu w punktach. |
| $P_{t-1}$ | W mianowniku: wartość, względem której mierzymy zmianę. |

**Czytanie wzoru:** „R z indeksem t to zmiana poziomu indeksu podzielona przez poprzedni poziom.”

Przykład: $(20\,200-20\,000)/20\,000=0{,}01=1\%$. Indeks dolny $t-1$ oznacza poprzednią sesję; nie odejmujemy jedynki od samego poziomu indeksu.


**Slajd 6. Logarytmiczna stopa zwrotu — 35 sekund | 2:25–3:00**

**Tekst do powiedzenia**

> Zwrot logarytmiczny opisuje tę samą zmianę przy użyciu logarytmu naturalnego. Dzielimy bieżący poziom indeksu przez poprzedni i obliczamy logarytm wyniku. Dla wzrostu o jeden procent otrzymujemy około 0,00995. Zwrot prosty i logarytmiczny mają ten sam znak, więc wskazują ten sam kierunek. Przy małych zmianach ich wartości są zbliżone. Za chwilę pokażę ważną zaletę zwrotów logarytmicznych: można je dodawać w czasie.

Wskaż: $\ln$ to logarytm naturalny, $r_t$ zwrot logarytmiczny, a $R_t$ zwrot prosty.

**Wzór i oznaczenia — notatki do nauki**

$$
r_t=\ln\frac{P_t}{P_{t-1}}=\ln(1+R_t),\qquad R_t=e^{r_t}-1
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $r_t$ | Małe r: logarytmiczna stopa zwrotu. |
| $R_t$ | Duże R: prosta stopa zwrotu. |
| $\ln$ | Logarytm naturalny. |
| $P_t/P_{t-1}$ | Stosunek obecnego poziomu indeksu do poprzedniego. |
| $1+R_t$ | Mnożnik zmiany, np. 1,01 dla wzrostu o 1%. |
| $e$ | Podstawa logarytmu naturalnego, około 2,71828. |
| $e^{r_t}-1$ | Przeliczenie zwrotu logarytmicznego na prosty. |

**Czytanie wzoru:** „Małe r z indeksem t to logarytm naturalny z ilorazu bieżącego i poprzedniego poziomu indeksu.”

Dla wzrostu o $1\%$: $r_t=\ln(1{,}01)\approx0{,}00995$. Ta liczba odpowiada około $0{,}995\%$ w skali procentowej zwrotu logarytmicznego.


**Slajd 7. Łączenie zwrotów z kilku sesji — 40 sekund | 3:00–3:40**

**Tekst do powiedzenia**

> To twierdzenie mówi, że suma zwrotów logarytmicznych z kolejnych sesji daje zwrot logarytmiczny za cały okres. Litery a i b oznaczają jego początek i koniec. Dowód polega na zapisaniu każdego zwrotu jako różnicy dwóch logarytmów. Wartości pośrednie pojawiają się raz z plusem i raz z minusem, więc się znoszą. Zostają tylko logarytmy końcowego i początkowego poziomu indeksu. Wniosek jest taki, że przy zwrotach logarytmicznych wystarczy dodawanie. Powrót do łącznego zwrotu prostego pokazuje dolny wzór.

Wskaż: redukcję wyrazów w ramce z dowodem. $\sum$ oznacza sumowanie, a $\exp(x)=e^x$.

**Wzór i oznaczenia — notatki do nauki**

$$
\sum_{j=a+1}^{b}r_j=\ln\frac{P_b}{P_a}
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $a, b$ | Numery sesji początkowej i końcowej. |
| $j$ | Numer sesji zmieniający się przy sumowaniu. |
| $r_j$ | Zwrot logarytmiczny dla sesji j. |
| $\sum_{j=a+1}^{b}$ | Dodaj zwroty od sesji a+1 do sesji b, włącznie. |
| $P_a, P_b$ | Poziomy indeksu na początku i końcu okresu. |
| $\exp(x)=e^x$ | Funkcja wykładnicza; pozwala wrócić z sumy logarytmów do mnożnika zmiany. |

**Czytanie wzoru:** „Suma zwrotów logarytmicznych od sesji a plus jeden do sesji b jest równa logarytmowi stosunku końcowego poziomu do początkowego.”

**Dowód do zrozumienia:** $r_2+r_3=(\ln P_2-\ln P_1)+(\ln P_3-\ln P_2)=\ln P_3-\ln P_1$. Wyrazy z $\ln P_2$ się znoszą. Zaczynamy od $a+1$, bo ten zwrot opisuje zmianę z sesji $a$ do $a+1$.


**Slajd 8. Słaba stacjonarność i autokorelacja — 35 sekund | 3:40–4:15**

**Tekst do powiedzenia**

> Słaba stacjonarność oznacza, że średnia i wariancja procesu są stałe w czasie. Dodatkowo kowariancja zależy tylko od odległości między obserwacjami. Tę odległość oznaczamy przez k. Autokorelacja opisuje liniową zależność między wartościami tego samego procesu, na przykład oddalonymi o jedną sesję. Dzielimy w niej kowariancję przez wariancję. W analizie danych trzeba sprawdzić, czy takie założenia są uzasadnione dla badanego szeregu.

Wskaż: $\mathbb E$ to wartość oczekiwana, czyli teoretyczna średnia; $\gamma(0)$ to wariancja, a $\rho(k)$ autokorelacja.

**Wzór i oznaczenia — notatki do nauki**

$$
\mathbb E[X_t]=\mu,\qquad \operatorname{Cov}(X_t,X_{t-k})=\gamma(k),\qquad \rho(k)=\frac{\gamma(k)}{\gamma(0)}
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $X_t$ | Zmienna losowa procesu w chwili t. |
| $\mathbb E[X_t]$ | Wartość oczekiwana: teoretyczna średnia X w chwili t. |
| $\mu$ | Mi: stała średnia procesu. |
| $k$ | Opóźnienie, np. jedna lub pięć sesji. |
| $X_{t-k}$ | Wartość procesu sprzed k kroków. |
| $\operatorname{Cov}$ | Kowariancja: miara wspólnej zmienności. |
| $\gamma(k)$ | Gamma od k: autokowariancja dla odstępu k. |
| $\gamma(0)$ | Wariancja procesu. |
| $\rho(k)$ | Ro od k: autokorelacja dla odstępu k. |

**Czytanie wzoru:** „Wartość oczekiwana X w chwili t jest równa stałej mi. Kowariancja zależy tylko od odstępu k.”

Skończone drugie momenty oznaczają $\mathbb E[X_t^2]<\infty$. Warunek $\gamma(0)>0$ pozwala dzielić przez wariancję. Stała średnia procesu nie oznacza identycznych średnich policzonych z każdego fragmentu próby.


**Slajd 9. Spacer losowy i jego przyrosty — 40 sekund | 4:15–4:55**

**Tekst do powiedzenia**

> W spacerze losowym bieżąca wartość powstaje przez dodanie losowej zmiany do poprzedniej wartości. Zakładamy tutaj, że zmiany są niezależne, mają ten sam rozkład, średnią zero i stałą dodatnią wariancję. Po t krokach sumujemy t takich zmian. Z niezależności wynika, że ich wariancje się dodają, więc wariancja poziomu rośnie z czasem. Sam przyrost jest równy ostatniej losowej zmianie. Dlatego w tym modelu poziom jest niestacjonarny, a przyrosty są słabo stacjonarne. To przykład uzasadniający zainteresowanie zmianami szeregu.

Wskaż: $t\sigma^2$ — wariancja rośnie z liczbą kroków. To własność podanego modelu przy wskazanych założeniach.

**Wzór i oznaczenia — notatki do nauki**

$$
X_t=X_{t-1}+\varepsilon_t,\qquad \operatorname{Var}(X_t)=t\sigma^2,\qquad \Delta X_t=\varepsilon_t
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $X_0$ | Stała wartość początkowa. |
| $X_t, X_{t-1}$ | Bieżący i poprzedni poziom procesu. |
| $\varepsilon_t$ | Epsilon z indeksem t: nowa losowa zmiana. |
| $\operatorname{Var}$ | Wariancja: miara rozrzutu. |
| $\sigma^2$ | Sigma kwadrat: wariancja jednej losowej zmiany. |
| $t\sigma^2$ | Wariancja poziomu po t krokach. |
| $\Delta X_t$ | Przyrost X, równy X w chwili t minus poprzednie X. |

**Czytanie wzoru:** „Bieżący poziom to poprzedni poziom plus losowa zmiana epsilon.”

**Dowód do zrozumienia:** po rozwinięciu mamy $X_t=X_0+\varepsilon_1+\cdots+\varepsilon_t$. Wariancja stałej $X_0$ wynosi zero. Niezależność zmian daje zerowe kowariancje, więc dodajemy t wariancji równych $\sigma^2$. Wynik dotyczy podanych założeń modelu.


**Slajd 10. Wskaźnik siły względnej RSI — 45 sekund | 4:55–5:40**

**Tekst do powiedzenia**

> RSI porównuje wielkości ostatnich wzrostów i spadków. Każdą zmianę rozdzielamy na wielkość wzrostu albo wielkość spadku. Następnie wygładzamy te wartości, aby połączyć nowsze i wcześniejsze obserwacje. Litera A oznacza wygładzone wzrosty, a B wygładzone spadki. Wskaźnik obliczamy jako A podzielone przez sumę A i B, a wynik mnożymy przez sto. Gdy A wynosi 30, a B 10, otrzymujemy RSI równe 75. Oznacza to, że wygładzone wzrosty stanowią 75 procent tej sumy. Zwykle stosujemy okres wygładzania równy 14.

Wskaż: w ostatnim wzorze „wzrosty podzielone przez wzrosty i spadki łącznie”. Wartość 75 opisuje udział wielkości zmian.

**Wzór i oznaczenia — notatki do nauki**

$$
\begin{gathered}
U_t=\max(\Delta P_t,0),\quad D_t=\max(-\Delta P_t,0)\\
A_t=\frac{(n-1)A_{t-1}+U_t}{n},\quad B_t=\frac{(n-1)B_{t-1}+D_t}{n},\quad \mathrm{RSI}_t=100\frac{A_t}{A_t+B_t}
\end{gathered}
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $\Delta P_t$ | Zmiana poziomu indeksu: P_t minus P_{t-1}. |
| $\max(x,0)$ | Większa z wartości x i zero. |
| $U_t$ | Wielkość wzrostu; przy spadku zero. |
| $D_t$ | Dodatnio zapisana wielkość spadku; przy wzroście zero. |
| $A_t, B_t$ | Wygładzone wielkości wzrostów i spadków. |
| $A_{t-1}, B_{t-1}$ | Poprzednie wygładzone wartości. |
| $n$ | Okres wygładzania, zwykle 14. |
| $(n-1)/n, 1/n$ | Wagi poprzedniej wartości i nowej zmiany. |
| $100$ | Przeskalowanie udziału do przedziału od 0 do 100. |

**Czytanie wzoru:** „RSI to sto razy wygładzone wzrosty podzielone przez sumę wygładzonych wzrostów i spadków.”

Przy zmianie $-20$ pkt mamy $U_t=0$, $D_t=20$. Dla $n=14$ poprzednia średnia ma wagę $13/14$, a nowa zmiana $1/14$. Początek to średnie z 14 zmian, wymagające 15 poziomów. Dla $A_t=B_t=0$ prezentacja przyjmuje umownie RSI równe 50. RSI równe 75 opisuje udział wielkości zmian, a nie prawdopodobieństwo wzrostu.


**Slajd 11. Wskaźnik impetu i względna stopa zmiany — 30 sekund | 5:40–6:10**

**Tekst do powiedzenia**

> Wskaźnik impetu porównuje dzisiejszy poziom indeksu z poziomem sprzed wybranej liczby sesji. MOM pokazuje zmianę w punktach, a ROC w procentach. Jeśli poziom wzrósł z 20 tysięcy do 20 tysięcy 400 punktów, MOM wynosi 400 punktów, a ROC dwa procent. Litera n określa, jak daleko sięgamy wstecz. Dolny wzór łączy tę zmianę z wcześniej omówioną sumą zwrotów logarytmicznych.

Wskaż: w MOM odejmujemy poziomy, a w ROC obliczamy zmianę względną.

**Wzór i oznaczenia — notatki do nauki**

$$
\mathrm{MOM}_{t,n}=P_t-P_{t-n},\qquad \mathrm{ROC}_{t,n}=100\left(\frac{P_t}{P_{t-n}}-1\right)
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $\mathrm{MOM}_{t,n}$ | Impet w chwili t za n sesji: zmiana w punktach. |
| $\mathrm{ROC}_{t,n}$ | Względna zmiana za n sesji w skali procentowej. |
| $n$ | Liczba sesji wstecz. |
| $P_{t-n}$ | Poziom zamknięcia sprzed n sesji. |
| $\sum_{j=t-n+1}^{t}r_j$ | Suma zwrotów logarytmicznych za ten sam okres. |

**Czytanie wzoru:** „MOM to obecny poziom minus poziom sprzed n sesji. ROC pokazuje względną zmianę, pomnożoną przez sto.”

Przy zmianie z 20 000 do 20 400 mamy MOM = 400 pkt i ROC = 2, co oznacza 2%.


**Slajd 12. Zbieżność i rozbieżność średnich ruchomych MACD — 40 sekund | 6:10–6:50**

**Tekst do powiedzenia**

> MACD opiera się na dwóch średnich wykładniczych: szybszej o parametrze 12 i wolniejszej o parametrze 26. Szybsza średnia mocniej reaguje na najnowszą obserwację. Od jej wartości odejmujemy wolniejszą średnią i otrzymujemy linię MACD. Następnie wygładzamy samą linię MACD, uzyskując linię sygnału. Różnica między nimi tworzy histogram. W przykładzie MACD wynosi 80 punktów, a linia sygnału 60, więc histogram wynosi 20 punktów. Dodatni MACD oznacza, że szybsza średnia znajduje się powyżej wolniejszej.

Wskaż: kolejno dwie średnie, ich różnicę, linię sygnału i histogram. $\alpha$ to waga najnowszej obserwacji w średniej.

**Wzór i oznaczenia — notatki do nauki**

$$
\begin{gathered}
E_{n,t}(Z)=\alpha_n Z_t+(1-\alpha_n)E_{n,t-1}(Z),\quad \alpha_n=\frac2{n+1}\\
\mathrm{MACD}_t=E_{12,t}(P)-E_{26,t}(P),\quad S_t=E_{9,t}(\mathrm{MACD}),\quad H_t=\mathrm{MACD}_t-S_t
\end{gathered}
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $Z, Z_t$ | Wygładzany szereg i jego najnowsza obserwacja. |
| $E_{n,t}(Z)$ | Średnia wykładnicza szeregu Z o parametrze n w chwili t. |
| $E_{n,t-1}(Z)$ | Poprzednia wartość tej średniej. |
| $\alpha_n$ | Alfa z indeksem n: waga najnowszej obserwacji. |
| $1-\alpha_n$ | Waga poprzedniej wartości średniej. |
| $E_{12,t}(P), E_{26,t}(P)$ | Szybsza i wolniejsza średnia poziomów indeksu. |
| $\mathrm{MACD}_t$ | Różnica szybszej i wolniejszej średniej. |
| $S_t$ | Linia sygnału, czyli EMA linii MACD o parametrze 9. |
| $H_t$ | Histogram: MACD minus linia sygnału. |

**Czytanie wzoru:** „Nowa średnia to ważona suma najnowszej obserwacji i poprzedniej średniej. MACD jest różnicą dwóch takich średnich.”

Średnia wykładnicza zachowuje wpływ starszych danych poprzez poprzednią wartość. Parametry 12 i 26 nie oznaczają odcięcia wszystkich starszych obserwacji. Początek każdej EMA w prezentacji ustalono jako średnią pierwszych n dostępnych wartości.


**Slajd 13. Od szeregu do prognozy kierunku — 45 sekund | 6:50–7:35**

**Tekst do powiedzenia**

> Żeby zastosować model, trzeba przygotować cechy i etykiety. Cechy to liczby opisujące znaną historię indeksu. Wektor x zawiera tutaj ostatnie zwroty oraz ich zmienność. Można rozszerzyć go o przedstawione wskaźniki. Etykieta y mówi, czy na kolejnej sesji wystąpi wzrost. Jeden oznacza wzrost, a zero spadek lub brak zmiany. Model na podstawie cech wyznacza ocenę q. Jeśli ocena osiągnie ustalony próg tau, prognozujemy wzrost. Prawdziwą etykietę poznamy dopiero po zakończeniu następnej sesji.

Wskaż: $\mathbf x_t$ to dane wejściowe, $y_t$ rzeczywista odpowiedź, a $\widehat y_t$ prognoza. Symbol $\mathbf1\{\cdot\}$ daje 1, gdy warunek zachodzi, i 0 w przeciwnym razie.

**Wzór i oznaczenia — notatki do nauki**

$$
\mathbf x_t=(r_t,\ldots,r_{t-L+1},s_{t,L}),\quad y_t=\mathbf1\{R_{t+1}>0\},\quad q_t=f(\mathbf x_t),\quad\widehat y_t=\mathbf1\{q_t\ge\tau\}
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $\mathbf x_t$ | Wektor cech: zestaw liczb dostępnych po sesji t. |
| $L$ | Liczba ostatnich zwrotów w oknie, co najmniej 2. |
| $r_{t-L+1}$ | Najstarszy zwrot w tym oknie. |
| $s_{t,L}$ | Odchylenie standardowe ostatnich L zwrotów. |
| $y_t$ | Rzeczywista etykieta opisująca następną sesję. |
| $R_{t+1}$ | Zwrot prosty następnej sesji. |
| $\mathbf1\{A\}$ | Wskaźnik warunku: 1, jeżeli A zachodzi, i 0 w przeciwnym razie. |
| $f$ | Model. |
| $q_t$ | Ocena wyznaczona przez model. |
| $\tau$ | Tau: próg decyzji. |
| $\widehat y_t$ | Y z daszkiem: prognoza klasy. |

**Czytanie wzoru:** „X to dane wejściowe, y rzeczywista odpowiedź, q ocena modelu, a y z daszkiem prognoza po porównaniu oceny z progiem tau.”

Dla $q_t=0{,}7$ i $\tau=0{,}5$ prognoza wynosi 1. Etykieta 0 obejmuje zarówno spadek, jak i brak zmiany.


**Slajd 14. Walidacja chronologiczna — 45 sekund | 7:35–8:20**

**Tekst do powiedzenia**

> Walidacja krok po kroku odtwarza kolejność wykonywania prognoz. Najpierw uczymy model na przeszłych przykładach, dla których znamy już odpowiedzi. Potem prognozujemy kolejną sesję. Po jej zakończeniu sprawdzamy prognozę i przesuwamy się o jeden krok. W tym zapisie ostatnia znana etykieta ma indeks t minus jeden, ponieważ opisuje właśnie zakończoną sesję t. Etykieta z indeksem t wymaga jeszcze wyniku następnej sesji. Również parametry modelu i próg decyzji dobieramy na wcześniejszych danych, przed końcowym testem.

Wskaż: $\mathcal D_t$ oznacza dostępny zbiór uczący. Przy stałym początku treningu zbiór ten rozszerza się z każdym krokiem.

**Wzór i oznaczenia — notatki do nauki**

$$
\mathcal D_t=\{(\mathbf x_i,y_i):i_0\le i\le t-1\},\qquad q_t=f_{\mathcal D_t}(\mathbf x_t)
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $\mathcal D_t$ | D z indeksem t: dostępny zbiór uczący. |
| $(\mathbf x_i,y_i)$ | Para: cechy przykładu i jego znana etykieta. |
| $i$ | Numer przykładu uczącego. |
| $i_0$ | Numer pierwszego przykładu treningowego. |
| $t-1$ | Indeks ostatniej dostępnej etykiety. |
| $f_{\mathcal D_t}$ | Model wyuczony na zbiorze D z indeksem t. |
| $:$ | W zapisie zbioru: «takich, że»; po nim podano warunek wyboru. |

**Czytanie wzoru:** „Zbiór D zawiera przykłady od i zero do t minus jeden, których etykiety już znamy.”

Po sesji 100 znamy $R_{100}$ i $y_{99}$. Etykieta $y_{100}$ wymaga $R_{101}$. Cechy bieżącej sesji mogą być już znane, mimo że jej etykieta dotycząca przyszłości nie jest znana.


**Slajd 15. Las losowy — 40 sekund | 8:20–9:00**

**Tekst do powiedzenia**

> Las losowy łączy decyzje wielu drzew klasyfikacyjnych. W pokazanej wersji każde drzewo głosuje za wzrostem albo za drugą klasą. Dodajemy głosy za wzrostem i dzielimy przez liczbę drzew. Jeśli 70 ze 100 drzew wskazuje wzrost, ocena wynosi 0,70. Przy progu 0,5 daje to prognozę wzrostu. Różnorodność drzew uzyskujemy przez losowanie prób uczących ze zwracaniem oraz rozważanie losowych podzbiorów cech podczas podziałów. Końcowa decyzja powstaje przez połączenie ich głosów.

Wskaż: $B$ to liczba drzew, a $h_b$ głos pojedynczego drzewa. Ocena 0,70 oznacza w tym wzorze udział głosów.

**Wzór i oznaczenia — notatki do nauki**

$$
q_{\mathrm{RF}}(\mathbf x)=\frac1B\sum_{b=1}^{B}h_b(\mathbf x),\qquad \widehat y_{\mathrm{RF}}=\mathbf1\{q_{\mathrm{RF}}\ge\tau\}
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $\mathrm{RF}$ | Skrót nazwy lasu losowego. |
| $B$ | Liczba drzew. |
| $b$ | Numer drzewa. |
| $h_b(\mathbf x)$ | Głos drzewa numer b dla podanych cech: 0 albo 1. |
| $\sum_{b=1}^{B}h_b(\mathbf x)$ | Liczba głosów za wzrostem. |
| $1/B$ | Podzielenie liczby głosów przez liczbę drzew. |
| $q_{\mathrm{RF}}$ | Udział głosów za wzrostem. |
| $\tau$ | Próg zamiany oceny na klasę. |

**Czytanie wzoru:** „Ocena lasu to suma głosów drzew podzielona przez ich liczbę.”

Przykład 70 głosów na 100 daje 0,70. To udział głosów w pokazanej wersji modelu; sam ten rachunek nie dowodzi, że rzeczywiste prawdopodobieństwo wzrostu wynosi dokładnie 70%.


**Slajd 16. XGBoost i funkcja celu — 45 sekund | 9:00–9:45**

**Tekst do powiedzenia**

> XGBoost tworzy model, dodając kolejne drzewa. Każde nowe drzewo wnosi poprawkę do dotychczasowego wyniku. Parametr eta określa, jak mocno ta poprawka wpływa na model. Przy wyborze drzewa wykorzystujemy funkcję celu, która łączy stratę i kary. Strata logistyczna ocenia dopasowanie do rzeczywistych etykiet. Kara zależna od gamma uwzględnia liczbę liści, a kara zależna od lambdy wielkość ich wag. Dobór drzewa uwzględnia więc jakość dopasowania i jego złożoność. Kolejne dwa slajdy pokazują, skąd bierze się wzór na wagę liścia.

Wskaż: górny wzór mówi „poprzedni wynik plus poprawka”. W pokazanej funkcji celu dobieramy drzewo przed zmniejszeniem jego wkładu przez $\eta$.

**Wzór i oznaczenia — notatki do nauki**

$$
\begin{gathered}
F_m(\mathbf x)=F_{m-1}(\mathbf x)+\eta f_m(\mathbf x)\\
\mathcal L_m=\sum_i\ell(y_i,F_{m-1}(\mathbf x_i)+f_m(\mathbf x_i))+\gamma J+\frac\lambda2\sum_{j=1}^{J}w_j^2,\quad \ell(y,z)=\ln(1+e^z)-yz
\end{gathered}
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $m$ | Numer kroku dodawania drzewa. |
| $F_{m-1}, F_m$ | Wynik całego modelu przed poprawką i po poprawce. |
| $f_m$ | Nowe drzewo. |
| $\eta$ | Eta: tempo uczenia. |
| $\mathcal L_m$ | Funkcja celu dla doboru drzewa. |
| $\ell$ | Mała litera el: funkcja straty. |
| $i$ | Numer obserwacji uczącej. |
| $y_i, \mathbf x_i$ | Etykieta i cechy obserwacji. |
| $z$ | Surowy wynik przed przekształceniem sigmoidą. |
| $J, j$ | Liczba liści i numer konkretnego liścia. |
| $w_j$ | Waga, czyli poprawka przypisana do liścia. |
| $\gamma$ | Gamma: parametr kary za liczbę liści. |
| $\lambda$ | Lambda: parametr kary za wielkość wag. |
| $\sum_j w_j^2$ | Suma kwadratów wag. |

**Czytanie wzoru:** „Nowy wynik to poprzedni wynik plus eta razy poprawka nowego drzewa. Funkcja celu łączy stratę z karami.”

Liść to końcowy węzeł drzewa, który przypisuje wynik trafiającym do niego obserwacjom. Funkcja doboru drzewa jest pokazana przed zmniejszeniem jego wkładu przez eta.


**Slajd 17. Przybliżenie Taylora w XGBoost — 45 sekund | 9:45–10:30**

**Tekst do powiedzenia**

> Rozwinięcie Taylora pozwala przybliżyć zmianę straty po dodaniu małej poprawki. Litera z oznacza dotychczasowy wynik modelu, a d poprawkę. W przybliżeniu używamy pierwszej pochodnej g i drugiej pochodnej h. Pierwsza opisuje początkowy kierunek zmiany straty, a druga jej krzywiznę. Dla straty logistycznej otrzymujemy podane proste wzory zależne od oceny p i etykiety y. Dowód polega na obliczeniu tych dwóch pochodnych i zastosowaniu wzoru Taylora. W przybliżonym celu XGBoost pomija resztę oznaczoną dużym O.

Wskaż: kolejne składniki oznaczają „dotychczasowa strata”, „wpływ liniowy” i „poprawka kwadratowa”. $O(d_i^3)$ opisuje resztę w pobliżu zera.

**Wzór i oznaczenia — notatki do nauki**

$$
\begin{gathered}
\ell(y_i,z_i+d_i)=\ell(y_i,z_i)+g_id_i+\tfrac12h_id_i^2+O(d_i^3)\\
p_i=\sigma(z_i),\qquad g_i=p_i-y_i,\qquad h_i=p_i(1-p_i)
\end{gathered}
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $z_i$ | Dotychczasowy surowy wynik modelu. |
| $d_i$ | Poprawka nowego drzewa. |
| $g_i$ | Pierwsza pochodna straty po wyniku z. |
| $h_i$ | Druga pochodna straty po wyniku z. |
| $g_id_i$ | Liniowy składnik zmiany straty. |
| $\tfrac12h_id_i^2$ | Składnik kwadratowy uwzględniający krzywiznę. |
| $O(d_i^3)$ | Reszta ograniczona przez stałą razy moduł d_i do trzeciej potęgi, blisko zera. |
| $p_i$ | Ocena prawdopodobieństwa wzrostu. |
| $\sigma(z)=1/(1+e^{-z})$ | Sigma od z: funkcja sigmoidalna. |
| $\ell'_z,\ \ell''_{zz}$ | Pierwsza i druga pochodna po z. |
| $d_i\to0$ | Poprawka d_i dąży do zera. |

**Czytanie wzoru:** „Strata po poprawce jest równa starej stracie plus składnik liniowy, składnik kwadratowy i reszta.”

**Dowód do zrozumienia:** różniczkujemy $\ell(y,z)=\ln(1+e^z)-yz$. Dostajemy $\ell'_z=\sigma(z)-y$, a po kolejnym różniczkowaniu $\ell''_{zz}=\sigma(z)(1-\sigma(z))$. Podstawiamy do Taylora. Dla $p_i=0{,}3$, $y_i=1$: $g_i=-0{,}7$, $h_i=0{,}21$.


**Slajd 18. Optymalna waga liścia XGBoost — 45 sekund | 10:30–11:15**

**Tekst do powiedzenia**

> Ustalamy teraz jeden liść drzewa. Wszystkie obserwacje, które do niego trafiły, dostają tę samą poprawkę w. Sumy pierwszych i drugich pochodnych oznaczamy przez G i H. Funkcja celu dla tego liścia ma postać kwadratową. Aby znaleźć minimum, obliczamy jej pochodną i przyrównujemy ją do zera. Otrzymujemy wagę równą minus G podzielone przez sumę H i lambdy. Dodatnia druga pochodna potwierdza, że jest to jedyne minimum. Przy tych samych G i H zwiększenie lambdy zmniejsza wartość bezwzględną niezerowej wagi.

Wskaż: pierwszy wiersz dowodu wyznacza punkt, a drugi sprawdza minimum. Gwiazdka przy $w_j^*$ oznacza wagę optymalną.

**Wzór i oznaczenia — notatki do nauki**

$$
\begin{gathered}
Q_j(w)=G_jw+\tfrac12(H_j+\lambda)w^2,\qquad w_j^*=-\frac{G_j}{H_j+\lambda}\\
G_j=\sum_{i\in I_j}g_i,\qquad H_j=\sum_{i\in I_j}h_i
\end{gathered}
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $j$ | Numer liścia. |
| $I_j$ | Zbiór indeksów obserwacji w liściu j. |
| $i\in I_j$ | Sumujemy tylko po obserwacjach należących do tego liścia. |
| $G_j, H_j$ | Sumy pierwszych i drugich pochodnych w liściu. |
| $w$ | Rozważana waga liścia. |
| $w_j^*$ | Optymalna waga; gwiazdka oznacza optimum. |
| $\lambda$ | Parametr regularyzacji. |
| $Q_j(w)$ | Przybliżona funkcja celu dla liścia. |
| $Q_j'(w), Q_j''(w)$ | Pierwsza i druga pochodna po wadze w. |
| $H_j+\lambda>0$ | Warunek dodatniej drugiej pochodnej i jedynego minimum. |

**Czytanie wzoru:** „Optymalna waga liścia to minus G podzielone przez sumę H i lambdy.”

**Dowód krok po kroku:** $Q_j'(w)=G_j+(H_j+\lambda)w$. Przyrównanie do zera daje $(H_j+\lambda)w=-G_j$, czyli podaną wagę. Druga pochodna wynosi $H_j+\lambda>0$, więc funkcja kwadratowa jest ściśle wypukła. Dla $G=-6$, $H=2$: lambda 1 daje wagę 2, a lambda 4 wagę 1. Porównujemy ten sam liść i te same sumy pochodnych.


**Slajd 19. Miary jakości prognozy kierunku — 50 sekund | 11:15–12:05**

**Tekst do powiedzenia**

> Jakość prognoz opisuję kilkoma miarami. Trafność mówi, jaka część wszystkich prognoz była poprawna. Precyzja odpowiada na pytanie: ile spośród przewidzianych wzrostów rzeczywiście wystąpiło? Czułość pokazuje, jaką część wszystkich rzeczywistych wzrostów wykrył model. Miara F jeden łączy precyzję i czułość. AUC ocenia uporządkowanie ocen modelu: sprawdza, czy sesja wzrostowa otrzymuje wyższą ocenę niż sesja z drugiej klasy. Remisy liczymy z połową wagi. Dzięki temu oceniamy zarówno decyzje przy wybranym progu, jak i uporządkowanie ocen.

Wskaż: $TP,TN$ to poprawne klasyfikacje, $FP$ fałszywe prognozy wzrostu, a $FN$ pominięte wzrosty.

**Wzór i oznaczenia — notatki do nauki**

$$
\begin{gathered}
\mathrm{Trafność}=\frac{TP+TN}{N},\quad \mathrm{Precyzja}=\frac{TP}{TP+FP},\quad \mathrm{Czułość}=\frac{TP}{TP+FN},\quad F_1=\frac{2TP}{2TP+FP+FN}\\
\mathrm{AUC}=\mathbb P(S^+>S^-)+\tfrac12\mathbb P(S^+=S^-)
\end{gathered}
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $TP$ | Przewidziano wzrost i wystąpił wzrost. |
| $TN$ | Przewidziano brak wzrostu i wzrost nie wystąpił. |
| $FP$ | Przewidziano wzrost, który nie wystąpił. |
| $FN$ | Nie przewidziano wzrostu, który wystąpił. |
| $N$ | Liczba wszystkich ocenianych prognoz. |
| $F_1$ | Miara łącząca precyzję i czułość. |
| $\mathbb P$ | Prawdopodobieństwo. |
| $S^+, S^-$ | Niezależnie losowane oceny z rzeczywistej klasy wzrostowej i klasy bez wzrostu. |
| $S^+=S^-$ | Remis ocen, liczony z połową wagi. |

**Czytanie wzoru:** „Trafność to poprawne prognozy przez wszystkie prognozy. AUC ocenia, czy ocena sesji wzrostowej przewyższa ocenę sesji z drugiej klasy.”

Dla TP = 8, TN = 7, FP = 2, FN = 3: trafność 75%, precyzja 80%, czułość około 72,7%, F1 około 0,762. Znaki plus i minus przy S oznaczają klasy. Wymagamy dodatnich mianowników we wzorach miar.


**Slajd 20. Sygnał, wykonanie i koszty — 55 sekund | 12:05–13:00**

**Tekst do powiedzenia**

> Po zamknięciu sesji model wyznacza ocenę i na jej podstawie ustalamy pozycję. Jeden oznacza utrzymywanie pozycji, a zero pozostawanie w gotówce. W tej symulacji decyzję realizujemy na kolejnym otwarciu i mierzymy zwrot do następnego otwarcia. Od wyniku odejmujemy koszt, gdy zmieniamy pozycję. Przy zachowaniu tej samej pozycji ten koszt wynosi zero. Ważne jest rozróżnienie okresów: etykieta modelu dotyczy zmiany między zamknięciami, a wynik strategii okresu między wskazanymi otwarciami. Zachowujemy ten podział w całym badaniu, ponieważ prognozę i transakcję oceniamy według odpowiednich momentów.

Wskaż: $a_t$ to pozycja, $c$ koszt zmiany pozycji, a $u_t$ zwrot po kosztach. $|a_t-a_{t-1}|$ wynosi 1 przy zmianie pozycji i 0 przy jej utrzymaniu.

**Wzór i oznaczenia — notatki do nauki**

$$
a_t=\mathbf1\{q_t\ge\tau\},\quad R_t^{\mathrm{exec}}=\frac{O_{t+2}}{O_{t+1}}-1,\quad u_t=a_tR_t^{\mathrm{exec}}-c\lvert a_t-a_{t-1}\rvert
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $a_t$ | Pozycja: 1 oznacza utrzymywanie pozycji, 0 gotówkę. |
| $a_{t-1}$ | Poprzednia pozycja. |
| $a_0=0$ | Początkowo gotówka. |
| $O_t$ | Litera O: poziom indeksu na otwarciu sesji. |
| $O_{t+1}$ | Otwarcie realizacji decyzji po sesji t. |
| $O_{t+2}$ | Otwarcie kończące okres pomiaru zwrotu. |
| $R_t^{\mathrm{exec}}$ | Zwrot w okresie wykonania; exec jest etykietą, nie potęgą. |
| $c$ | Koszt zmiany pozycji jako część kapitału. |
| $\lvert a_t-a_{t-1}\rvert$ | 1 przy wejściu lub wyjściu, 0 przy zachowaniu pozycji. |
| $u_t$ | Zwrot strategii po kosztach. |
| $1+u_t>0$ | Dodatni mnożnik kapitału. |

**Czytanie wzoru:** „Zwrot netto to pozycja razy zwrot okresu utrzymywania, pomniejszone o koszt zmiany pozycji.”

Przy wejściu w pozycję, zwrocie 1% i koszcie 0,1% mamy w tym uproszczeniu 0,9%. Etykieta dotyczy zamknięcie–zamknięcie, a wynik strategii wskazanego okresu otwarcie–otwarcie. Te okresy trzeba rozróżniać.


**Slajd 21. Kapitał, obsunięcie i wskaźnik Sharpe'a — 45 sekund | 13:00–13:45**

**Tekst do powiedzenia**

> Wartość kapitału po kolejnym okresie otrzymujemy, mnożąc poprzedni kapitał przez jeden plus zwrot po kosztach. Następnie sprawdzamy ryzyko. Maksymalne obsunięcie to największy procentowy spadek kapitału od wcześniej osiągniętego szczytu. Na przykład spadek z 10 tysięcy do 8 tysięcy oznacza obsunięcie o 20 procent. Wskaźnik Sharpe'a dzieli średnią nadwyżkę zwrotu ponad stopę wolną od ryzyka przez jej odchylenie standardowe. Otrzymujemy więc miarę odnoszącą średnią nadwyżkę do jej zmienności. Porównania wykonujemy dla tej samej częstotliwości danych.

Wskaż: $V_t$ to kapitał, $M_t$ wcześniejszy szczyt, a $d_t$ nadwyżka zwrotu. Wzór Sharpe'a na slajdzie jest miarą dla częstotliwości użytych obserwacji.

**Wzór i oznaczenia — notatki do nauki**

$$
\begin{gathered}
V_t=V_{t-1}(1+u_t),\quad M_t=\max_{0\le j\le t}V_j,\quad \mathrm{MDD}=\max_{0\le t\le N}\left(1-\frac{V_t}{M_t}\right)\\
d_t=u_t-r_{f,t},\qquad \widehat S=\frac{\bar d}{s_d}
\end{gathered}
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $V_0$ | Kapitał początkowy. |
| $V_t, V_{t-1}$ | Kapitał bieżący i poprzedni. |
| $1+u_t$ | Mnożnik kapitału uwzględniający zwrot netto. |
| $M_t$ | Najwyższy kapitał osiągnięty do chwili t, włącznie. |
| $1-V_t/M_t$ | Bieżące obsunięcie od dotychczasowego szczytu. |
| $\mathrm{MDD}$ | Największe obsunięcie w całym okresie. |
| $N$ | Liczba okresów strategii. |
| $r_{f,t}$ | Stopa wolna od ryzyka za ten sam okres co u_t. |
| $d_t$ | Nadwyżka zwrotu ponad stopę wolną od ryzyka. |
| $\bar d$ | Średnia nadwyżka zwrotu w próbie. |
| $s_d$ | Odchylenie standardowe nadwyżek w próbie, wymagane większe od zera. |
| $\widehat S$ | Oszacowany z danych wskaźnik Sharpe'a. |

**Czytanie wzoru:** „Kapitał mnożymy przez jeden plus zwrot. Obsunięcie to spadek od szczytu. Sharpe to średnia nadwyżka zwrotu podzielona przez jej odchylenie.”

Kapitał 10 000 zł i zwrot 1% dają 10 100 zł. Szczyt 10 000 zł i późniejszy kapitał 8 000 zł dają 20% obsunięcia. Wzór Sharpe'a na slajdzie jest dla częstotliwości użytych obserwacji; sam w sobie nie wykonuje przeliczenia na rok.


**Slajd 22. Trafność prognozy a wynik strategii — 40 sekund | 13:45–14:25**

**Tekst do powiedzenia**

> Ten przykład pokazuje najważniejszy wniosek prezentacji. Mamy dwa wzrosty po jeden procent i jeden spadek o dziesięć procent. Obie reguły poprawnie rozpoznają dwa z trzech okresów. Pierwsza utrzymuje pozycję przez cały czas i traci około 8,2 procent. Druga utrzymuje ją tylko podczas jednego wzrostu i zyskuje jeden procent. Trafność jest taka sama, ale wynik kapitału jest różny. Dlatego w pracy ocenię również wielkość zwrotów, koszty i ryzyko strategii.

Wskaż: w tabeli jednakowa trafność $2/3$, ale różne zwroty. W tym przykładzie przyjęto zerowe koszty i zgodne okresy prognozy oraz transakcji.

Jeżeli przechodzisz przez wszystkie slajdy, dodaj: „Uzupełnię teraz ten opis o kilka własności matematycznych”. W wariancie 15-minutowym kliknij „Przejdź do pytań” i otwórz slajd 29.

**Wzór i oznaczenia — notatki do nauki**

$$
1{,}01^2\cdot0{,}90-1=-8{,}191\%
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $1{,}01$ | Mnożnik kapitału przy wzroście o 1%. |
| $1{,}01^2$ | Dwa kolejne wzrosty o 1%. |
| $0{,}90$ | Mnożnik przy spadku o 10%. |
| $\cdot$ | Mnożenie: składanie kolejnych zmian kapitału. |
| $-1$ | Odjęcie jedności zamienia mnożnik kapitału na stopę zwrotu. |
| $2/3$ | Dwie poprawne prognozy na trzy. |
| $(1,1,1), (0,1,0)$ | Kolejne prognozy klas w trzech okresach. |

**Czytanie wzoru:** „Kapitał mnożymy kolejno przez 1,01, 1,01 i 0,90, a potem odejmujemy jeden, aby dostać stopę zwrotu.”

Rzeczywiste etykiety to (1,1,0). Prognoza (0,1,0) myli się w pierwszym okresie, a trafia w drugim i trzecim. Koszty w tym przykładzie wynoszą zero.


**Slajd 23. Przybliżenie zwrotu logarytmicznego — 25 sekund | 14:25–14:50**

**Tekst do powiedzenia**

> Dla małych zmian zwrot logarytmiczny jest bliski prostemu. Wzór Taylora pokazuje, że pierwsza poprawka to minus połowa kwadratu zwrotu prostego. Nierówność mówi dodatkowo, że logarytm z jeden plus R jest nie większy od R. W dowodzie różnica obu stron ma minimum równe zero, co uzasadnia tę nierówność.

Wskaż: przybliżenie dotyczy małych zmian, a nierówność obowiązuje dla każdego $R>-1$.

**Wzór i oznaczenia — notatki do nauki**

$$
\ln(1+R)=R-\frac{R^2}{2}+O(R^3),\qquad \ln(1+R)\le R
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $R$ | Prosty zwrot. |
| $R\to0$ | Rozpatrujemy zmiany zbliżające się do zera. |
| $-R^2/2$ | Pierwsza poprawka względem przybliżenia logarytmu przez R. |
| $O(R^3)$ | Reszta ograniczona przez stałą razy moduł R do trzeciej potęgi blisko zera. |
| $g(R)$ | Pomocnicza funkcja R minus logarytm z 1+R. |
| $g'(R)$ | Pochodna tej funkcji. |
| $(-1,0)$ | Przedział między minus jeden a zerem, bez końców. |
| $(0,\infty)$ | Wszystkie dodatnie liczby. |

**Czytanie wzoru:** „Logarytm z jeden plus R jest dla małych R w przybliżeniu równy R minus połowa R do kwadratu.”

**Dowód nierówności:** $g'(R)=R/(1+R)$. Dla $R>-1$ mianownik jest dodatni, więc pochodna jest ujemna przed zerem i dodatnia po zerze. Minimum g wynosi $g(0)=0$, zatem $R-\ln(1+R)\ge0$. Przybliżenie Taylora jest lokalne, a nierówność obowiązuje w całej dziedzinie $R>-1$.


**Slajd 24. Średnia, zmienność i kształt rozkładu — 30 sekund | 14:50–15:20**

**Tekst do powiedzenia**

> Średnia opisuje przeciętny zwrot w próbie. Odchylenie standardowe pokazuje, jak bardzo zwroty różnią się od tej średniej. Kolejne charakterystyki opisują kształt rozkładu: skośność jego asymetrię, a nadmiar kurtozy wykorzystuje czwartą potęgę odchyleń od średniej. Dlatego duże odchylenia mają w nim wysoką wagę. Te miary uzupełniają opis danych użytych do uczenia modeli.

Wskaż: w odchyleniu standardowym mianownik wynosi $n-1$, a w momentach $m_j$ wynosi $n$ — zgodnie z podanymi definicjami.

**Wzór i oznaczenia — notatki do nauki**

$$
\bar r=\frac1n\sum_{t=1}^{n}r_t,\quad s_r=\sqrt{\frac1{n-1}\sum_{t=1}^{n}(r_t-\bar r)^2},\quad m_j=\frac1n\sum_{t=1}^{n}(r_t-\bar r)^j
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $n$ | Liczba zwrotów w próbie, większa od 1. |
| $\bar r$ | R z kreską: średnia zwrotów. |
| $r_t-\bar r$ | Odchylenie jednego zwrotu od średniej. |
| $s_r$ | Odchylenie standardowe zwrotów z próby. |
| $n-1$ | Liczba stopni swobody w przedstawionej wariancji z próby. |
| $m_j$ | Empiryczny moment centralny rzędu j. |
| $j$ | Potęga odchyleń od średniej. |
| $m_2$ | Średnia kwadratów odchyleń, z mianownikiem n. |
| $m_3/m_2^{3/2}$ | Skośność. |
| $m_4/m_2^2-3$ | Nadmiar kurtozy. |
| $-3$ | Odjęcie kurtozy rozkładu normalnego. |

**Czytanie wzoru:** „Średnia to suma zwrotów przez ich liczbę. Odchylenie standardowe to pierwiastek z sumy kwadratów odchyleń podzielonej przez n minus jeden.”

Momenty m_j używają mianownika n. Wariancja z próby we wzorze na s_r używa n-1, więc $s_r^2=\frac{n}{n-1}m_2$. Skośność i nadmiar kurtozy wymagają $m_2>0$.


**Slajd 25. Zależność wielkości kolejnych zmian — 25 sekund | 15:20–15:45**

**Tekst do powiedzenia**

> Skupianie się zmienności oznacza, że duże zmiany często pojawiają się seriami. Ich kierunek może być różny. Dlatego porównujemy autokorelację samych zwrotów i ich wartości bezwzględnych. Moduł usuwa znak i pozostawia wielkość zmiany. W badaniu sprawdzę, czy ta opisana w literaturze regularność występuje także w analizowanych danych NASDAQ-100.

Wskaż: $r_t$ zawiera kierunek i wielkość, a $|r_t|$ samą wielkość. Daszek oznacza oszacowanie z danych.

**Wzór i oznaczenia — notatki do nauki**

$$
\widehat\rho_r(k),\qquad \widehat\rho_{\lvert r\rvert}(k)
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $\widehat\rho$ | Ro z daszkiem: autokorelacja oszacowana z danych. |
| $r$ | Dolny indeks wskazuje, że analizujemy zwroty ze znakiem. |
| $\lvert r\rvert$ | Dolny indeks wskazuje wartości bezwzględne zwrotów. |
| $k$ | Odstęp między porównywanymi obserwacjami. |

**Czytanie wzoru:** „Pierwsza autokorelacja dotyczy zwrotów, a druga wielkości zmian bez uwzględniania znaku.”

Moduł zmienia -2% w wielkość 2%. Daszek informuje o oszacowaniu z próby, a nie o znanym parametrze całego procesu.


**Slajd 26. Rozszerzony test Dickeya–Fullera — 30 sekund | 15:45–16:15**

**Tekst do powiedzenia**

> Test ADF służy do sprawdzania hipotezy o pierwiastku jednostkowym. W przedstawionej regresji bieżącą zmianę opisujemy przez poprzedni poziom oraz wcześniejsze zmiany. Hipoteza zerowa zakłada deltę równą zero. Alternatywa dotyczy stacjonarności wokół stałej średniej, przy założeniach tej specyfikacji. Wynik oceniamy według wartości krytycznych ADF. Brak odrzucenia hipotezy zerowej oznacza, że pytanie o stacjonarność pozostaje otwarte.

Wskaż: $\Delta X_t=X_t-X_{t-1}$, a $H_0$ to hipoteza zerowa.

**Wzór i oznaczenia — notatki do nauki**

$$
\Delta X_t=\alpha+\delta X_{t-1}+\sum_{j=1}^{p}\phi_j\Delta X_{t-j}+e_t,\qquad H_0:\delta=0
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $X_t$ | Wartość badanego szeregu. |
| $\Delta X_t$ | Zmiana: X_t minus X_{t-1}. |
| $\alpha$ | Alfa: stała w regresji. |
| $\delta$ | Mała delta: współczynnik przy poprzednim poziomie szeregu. |
| $p$ | Liczba opóźnionych różnic. |
| $j$ | Numer opóźnienia. |
| $\phi_j$ | Fi z indeksem j: współczynnik przy opóźnionej zmianie. |
| $\Delta X_{t-j}$ | Zmiana szeregu sprzed j kroków. |
| $e_t$ | Składnik błędu regresji. |
| $H_0, H_1$ | Hipoteza zerowa i alternatywna. |
| $H_0:\delta=0$ | Hipoteza zerowa: delta wynosi zero. |

**Czytanie wzoru:** „Bieżącą zmianę opisujemy przez stałą, poprzedni poziom, opóźnione zmiany i składnik błędu.”

Duża delta $\Delta$ oznacza różnicę, a mała delta $\delta$ współczynnik. W prostym modelu AR(1) $\delta=\varphi-1$, więc pierwiastek jednostkowy $\varphi=1$ daje $\delta=0$. Nieodrzucenie hipotezy zerowej nie rozstrzyga stacjonarności.


**Slajd 27. Drzewo klasyfikacyjne i indeks Giniego — 25 sekund | 16:15–16:40**

**Tekst do powiedzenia**

> Indeks Giniego opisuje wymieszanie klas w węźle drzewa. Jeżeli wszystkie obserwacje należą do jednej klasy, wynosi zero. Przy równych udziałach dwóch klas wynosi jedną drugą. Drzewo może wybierać podział, który najbardziej zmniejsza to wymieszanie. W dolnym wzorze uwzględniamy liczebność obu powstałych węzłów, aby odpowiednio zważyć ich niejednorodność.

Wskaż: $\Delta G$ to poprawa po podziale, a $|A|$ liczba obserwacji w węźle.

**Wzór i oznaczenia — notatki do nauki**

$$
G(A)=1-\sum_{c=0}^{1}p_c(A)^2,\quad \Delta G=G(A)-\frac{\lvert A_L\rvert}{\lvert A\rvert}G(A_L)-\frac{\lvert A_R\rvert}{\lvert A\rvert}G(A_R)
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $A$ | Zbiór obserwacji w danym węźle drzewa. |
| $c$ | Numer klasy: 0 albo 1. |
| $p_c(A)$ | Udział klasy c w węźle A. |
| $G(A)$ | Indeks Giniego tego węzła. |
| $A_L, A_R$ | Obserwacje w lewym i prawym węźle potomnym. |
| $\lvert A\rvert$ | Liczba obserwacji, a nie wartość bezwzględna liczby. |
| $\lvert A_L\rvert/\lvert A\rvert$ | Udział obserwacji skierowanych do lewego węzła. |
| $\Delta G$ | Zmniejszenie niejednorodności po podziale. |

**Czytanie wzoru:** „Od niejednorodności przed podziałem odejmujemy ważoną niejednorodność dwóch nowych węzłów.”

Gdy wszystkie obserwacje są jednej klasy, G = 0. Gdy udziały klas wynoszą po 1/2, G = 1/2. W tym wzorze c oznacza klasę; na slajdzie o strategii c oznaczało koszt.


**Slajd 28. Wariancja średniej z ocen drzew — 30 sekund | 16:40–17:10**

**Tekst do powiedzenia**

> Ten lemat pokazuje, dlaczego znaczenie ma różnorodność ocen drzew. W uproszczonym modelu zakładamy jednakowe wariancje i taką samą korelację każdej pary ocen. Gdy korelacja wynosi zero, wariancja średniej jest równa wariancji pojedynczej oceny podzielonej przez liczbę drzew. Przy stałej dodatniej korelacji pozostaje wspólny składnik. Dowód otrzymujemy przez dodanie wariancji i kowariancji oraz podzielenie przez kwadrat liczby drzew.

Wskaż: $B$ to liczba ocen, $v$ ich wariancja, a $\rho$ wspólna korelacja. Lemat dotyczy podanych założeń modelowych.

**Wzór i oznaczenia — notatki do nauki**

$$
\operatorname{Var}\left(\frac1B\sum_{b=1}^{B}Z_b\right)=v\left(\rho+\frac{1-\rho}{B}\right)
$$

| Symbol | Dokładne znaczenie |
|---|---|
| $Z_b$ | Losowa ocena drzewa numer b w modelowym rachunku. |
| $B$ | Liczba uśrednianych ocen. |
| $b, c$ | Numery dwóch drzew. |
| $b\ne c$ | Rozpatrujemy dwa różne drzewa. |
| $v$ | Wspólna wariancja pojedynczych ocen. |
| $\operatorname{Corr}$ | Korelacja. |
| $\rho$ | Ro: wspólna korelacja każdej pary różnych ocen. |
| $\frac1B\sum_bZ_b$ | Średnia ocen. |
| $v\rho$ | Składnik pozostający przy rosnącym B i stałym dodatnim ro. |
| $B(B-1)$ | Liczba uporządkowanych par różnych ocen w rozwinięciu wariancji sumy. |

**Czytanie wzoru:** „Wariancja średniej ocen zależy od wariancji pojedynczej oceny, liczby drzew i ich korelacji.”

**Dowód do zrozumienia:** wariancja sumy daje B składników v oraz B(B-1) kowariancji równych $\rho v$. Średnią dzielimy przez B, więc jej wariancję przez $B^2$. Dla v = 1, B = 100: przy ro = 0 wynik wynosi 0,01, a przy ro = 0,2 wynosi 0,208. Założenia wspólnej wariancji i wspólnej korelacji są częścią uproszczonego modelu.


**Slajd 29. Dziękuję za uwagę i pytania — 10 sekund | 17:10–17:20**

**Tekst do powiedzenia**

> Dziękuję za uwagę. Na tym slajdzie znajdują się trzy pytania do dyskusji: o dostępność danych, regularyzację modelu i związek trafności z wynikiem strategii.

Wskaż pytania. Jeżeli dyskusja ma odbyć się po prezentacji, pokaż jeszcze bibliografię, a następnie wróć do tego slajdu. Czas na odpowiedzi dolicz osobno.

**Slajd 30. Bibliografia I — 10 sekund | 17:20–17:30**

**Tekst do powiedzenia**

> Tutaj znajduje się pierwsza część bibliografii: źródła dotyczące szeregów czasowych, lasów losowych, XGBoost oraz drzew klasyfikacyjnych. Numery odpowiadają odsyłaczom na slajdach.

**Slajd 31. Bibliografia II — 10 sekund | 17:30–17:40**

**Tekst do powiedzenia**

> Druga część bibliografii obejmuje źródła dotyczące miar oceny prognoz, wskaźnika Sharpe'a oraz wskaźników technicznych. To źródła wykorzystane przy przedstawionych definicjach i wzorach.

**Odpowiedzi na trzy pytania końcowe — łącznie około 1–2 minut**

**1. Dlaczego w chwili $t$ ostatnia znana etykieta ma indeks $t-1$?**

> Etykieta z indeksem t opisuje następną sesję. Po zakończeniu sesji t jeszcze jej nie znamy. Znamy natomiast etykietę t minus jeden, bo dotyczy właśnie zakończonej sesji. Na przykład po sesji 100 możemy obliczyć etykietę 99, a etykietę 100 poznamy dopiero po sesji 101.

Pomocniczo: $y_{t-1}=\mathbf1\{R_t>0\}$, natomiast $y_t=\mathbf1\{R_{t+1}>0\}$.

**2. Jak parametr $\lambda$ wpływa na optymalną wagę liścia XGBoost?**

> Przy ustalonym liściu i tych samych G oraz H większa lambda zwiększa mianownik wzoru. Wartość bezwzględna niezerowej wagi maleje, więc poprawka modelu jest mniejsza. Na przykład dla G równego minus sześć i H równego dwa zwiększenie lambdy z jeden do czterech zmienia wagę z dwóch na jeden.

Pomocniczo: $w^*=-G/(H+\lambda)$. Przy $G=0$ waga pozostaje równa zero.

**3. Jak dwie strategie o takiej samej trafności mogą uzyskać różne stopy zwrotu?**

> Trafność liczy poprawne prognozy, a wynik strategii zależy również od wielkości zmian i kosztów. W naszym przykładzie obie reguły trafiają dwa razy na trzy. Jednak jedna utrzymuje pozycję podczas dużego spadku, a druga go omija. Dlatego pierwsza traci około 8,2 procent, a druga zyskuje jeden procent.

**Jak mówić o wzorach podczas wystąpienia**

Zapamiętaj sens działania: stopa zwrotu to zmiana względem poprzedniej wartości; RSI porównuje wielkości wzrostów i spadków; las losowy łączy głosy; XGBoost dodaje poprawki; obsunięcie mierzy spadek od szczytu. Przy dowodach wystarczy wskazać, co się redukuje, dlaczego wariancje się dodają albo dlaczego dodatnia druga pochodna daje minimum. Na slajdach 17 i 18 zrób krótką pauzę między wzorem a wnioskiem.

## Oznaczenia, które łatwo pomylić

| Oznaczenia | Różnica |
|---|---|
| $R_t$ i $r_t$ | Zwrot prosty i logarytmiczny. |
| $P_t$ i $\mathbb P$ | Poziom indeksu i prawdopodobieństwo. |
| $E_{n,t}$ i $\mathbb E$ | Średnia wykładnicza i wartość oczekiwana. |
| $\sigma^2$ i $\sigma(z)$ | Wariancja losowej zmiany i funkcja sigmoidalna. |
| $\gamma(k)$ i $\gamma$ w XGBoost | Autokowariancja i parametr kary za liczbę liści. |
| $H_t$ i $H_j$ | Histogram MACD i suma drugich pochodnych w liściu. |
| $G_j$ i $G(A)$ | Suma pierwszych pochodnych i indeks Giniego. |
| $d_i$ i $d_t$ | Poprawka drzewa w rozwinięciu Taylora i nadwyżka zwrotu we wskaźniku Sharpe'a. |
| $O_t$ i $O(R^3)$ | Poziom otwarcia i oznaczenie rzędu reszty. |
| $\Delta X_t$ i $\delta$ | Zmiana szeregu i współczynnik regresji ADF. |
| $c$ w strategii i $c$ w indeksie Giniego | Koszt zmiany pozycji i numer klasy. |
| $B_t$ w RSI i $B$ w lesie losowym | Wygładzone spadki i liczba drzew. |
| $S_t$, $S^+,S^-$ i $\widehat S$ | Linia sygnału MACD, oceny dwóch klas przy AUC i oszacowany wskaźnik Sharpe'a. |
| $\ell$ i $L$ | Funkcja straty i długość okna cech. |

Podczas wystąpienia przedstaw sens wzoru i najważniejsze symbole. Pozostałe oznaczenia możesz wyjaśnić, gdy pojawi się pytanie. Przykłady liczbowe w tym skrypcie służą objaśnieniu obliczeń.
