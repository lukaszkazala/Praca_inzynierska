from pathlib import Path
import re
import shutil

root = Path(__file__).resolve().parent.parent
source = (root / 'tmp/library_latest.tex').read_text(encoding='utf-8')
old_frames = re.findall(r'\\begin\{frame\}.*?\\end\{frame\}', source, re.S)
assert len(old_frames) == 29
notes = [frame[frame.index(r'\note{'):frame.rindex(r'\end{frame}')].strip() for frame in old_frames]
references = '\n'.join(line for line in source.splitlines() if line.startswith(r'\expandafter\newcommand\csname zrodlo@'))
references += r'\expandafter\newcommand\csname zrodlo@sklearn\endcsname{scikit-learn, \textit{Metrics and scoring: quantifying the quality of predictions}, sekcja 3.4. \href{https://scikit-learn.org/stable/modules/model_evaluation.html}{Dokumentacja}.}'
reference_keys = ['cont','breiman','chen','fpp','df','sd','cart','hanley','sharpe','wilder','aaii','talib','fidelitymacd','sklearn']
reference_numbers = '\n'.join(r'\expandafter\newcommand\csname nr@' + key + r'\endcsname{' + str(i) + '}' for i,key in enumerate(reference_keys,1))

preamble = r'''% Kompilator w Overleaf: pdfLaTeX. Plik jest samodzielny.
% Zmień \notatkifalse na \notatkitrue, aby otrzymać skrypt wystąpienia.
\documentclass[aspectratio=169,10pt]{beamer}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T1]{fontenc}
  \usepackage[utf8]{inputenc}
  \usepackage{lmodern}
\else
  \usepackage{fontspec}
  \setmainfont{lmroman10-regular.otf}[BoldFont=lmroman10-bold.otf,ItalicFont=lmroman10-italic.otf,BoldItalicFont=lmroman10-bolditalic.otf]
  \setsansfont{lmsans10-regular.otf}[BoldFont=lmsans10-bold.otf,ItalicFont=lmsans10-oblique.otf,BoldItalicFont=lmsans10-boldoblique.otf]
\fi
\usepackage[polish]{babel}
\usepackage{amsmath,amssymb,booktabs}
\usetheme{Madrid}
\definecolor{Blue}{HTML}{3333B2}
\definecolor{Lavender}{HTML}{DEDEFF}
\definecolor{PaleLavender}{HTML}{F5F5FF}
\definecolor{Teal}{HTML}{D6E9E8}
\definecolor{PaleTeal}{HTML}{F2FAF9}
\setbeamercolor{normal text}{fg=black,bg=white}
\setbeamercolor{structure}{fg=Blue}
\setbeamercolor{frametitle}{fg=Blue,bg=white}
\setbeamercolor{block title}{fg=black,bg=Lavender}
\setbeamercolor{block body}{fg=black,bg=PaleLavender}
\setbeamercolor{block title example}{fg=black,bg=Teal}
\setbeamercolor{block body example}{fg=black,bg=PaleTeal}
\setbeamercolor{palette primary}{fg=white,bg=Blue!65}
\setbeamercolor{palette secondary}{fg=white,bg=Blue!80}
\setbeamercolor{palette tertiary}{fg=white,bg=Blue}
\setbeamerfont{frametitle}{size=\Large,series=\mdseries}
\setbeamerfont{block title}{size=\normalsize,series=\mdseries}
\setbeamerfont{block body}{size=\small}
\setbeamerfont{block title example}{size=\normalsize,series=\mdseries}
\setbeamerfont{block body example}{size=\small}
\setbeamertemplate{navigation symbols}{}
\setbeamertemplate{itemize item}[circle]
\setbeamersize{text margin left=4mm,text margin right=4mm}
\setlength{\abovedisplayskip}{5pt}
\setlength{\belowdisplayskip}{5pt}
\newcommand{\ind}[1]{\mathbf{1}\!\left\{#1\right\}}
\newcommand{\odn}[1]{\hyperlink{ref-#1-\insertframenumber}{[\csname nr@#1\endcsname]}}
\newcommand{\ozn}[1]{\par\smallskip{\scriptsize\raggedright\textit{gdzie} #1\par}}
\newcommand{\zrodlo}[1]{\csname zrodlo@#1\endcsname}
\newcommand{\przypis}[1]{\hypertarget{ref-#1-\insertframenumber}{}[\csname nr@#1\endcsname]\enspace\zrodlo{#1}\par}
\newcommand{\zrodla}[1]{\par\vfill\smallskip{\fontsize{6}{7}\selectfont\color{black!70}\raggedright #1\par}}
\newcommand{\wniosek}[2]{\begin{exampleblock}{Wniosek #1}#2\end{exampleblock}}
\newenvironment{dowod}{\par\smallskip\begingroup\setlength{\fboxsep}{4pt}\begin{lrbox}{\proofbox}\begin{minipage}{\dimexpr\linewidth-2\fboxsep-2\fboxrule\relax}\footnotesize\textbf{Dowód.}\ }{\hfill$\square$\end{minipage}\end{lrbox}\noindent\fcolorbox{Blue!40}{PaleLavender}{\usebox{\proofbox}}\par\endgroup\smallskip}
\newsavebox{\proofbox}
\newif\ifnotatki
\notatkifalse
\ifnotatki\setbeameroption{show only notes}\fi
\title[Prognozowanie NASDAQ-100]{Analiza efektywności algorytmów uczenia maszynowego w prognozowaniu szeregów czasowych na przykładzie strategii inwestycyjnej dla indeksu NASDAQ-100}
\subtitle{Definicje, twierdzenia, lematy i wnioski}
\author[Łukasz Kazała]{Łukasz Kazała}
\institute[]{Politechnika Krakowska\\Matematyka stosowana}
\date[Listopad 2026]{Listopad 2026}
'''

frames = []
def slide(title, content, index, options='t'):
    frames.append(r'\begin{frame}[' + options + ']{' + title + '}\n' + content.strip() + '\n\n' + notes[index] + '\n' + r'\end{frame}')

frames.append(r'\begin{frame}\titlepage' + '\n' + notes[0] + '\n' + r'\end{frame}')
slide('Plan prezentacji', r'''
\begin{enumerate}
\item Cel pracy i szereg czasowy.
\item Stopy zwrotu i własności szeregu.
\item Wskaźniki opisujące zachowanie indeksu.
\item Walidacja chronologiczna i modele uczenia maszynowego.
\item Ocena prognoz, wyniku strategii i ryzyka.
\end{enumerate}
''', 1)

slide('Cel i problem badawczy', r'''
\begin{block}{Cel pracy}
Porównać las losowy (Random Forest) i XGBoost w prognozowaniu kierunku
dziennej zmiany NASDAQ-100 oraz ocenić wynik strategii po kosztach transakcyjnych.
\end{block}
\begin{block}{Zakres badania}
\begin{itemize}
\item Prognoza wzrostu na następnej sesji na podstawie danych historycznych.
\item Porównanie z klasą większościową wyznaczoną na danych uczących.
\item Ocena kapitału i ryzyka względem kupna i utrzymania pozycji (Buy and Hold).
\end{itemize}
\end{block}
\begin{exampleblock}{Cel oceny}
Sprawdzić trafność prognoz oraz ich znaczenie dla wyniku strategii.
\end{exampleblock}
''', 2)

slide('Szereg czasowy', r'''
\begin{block}{Definicja 1. Szereg czasowy (Time Series) \odn{fpp}}
Szereg czasowy to obserwacje uporządkowane według czasu. W pracy zapisuję
poziomy indeksu na zamknięciu kolejnych sesji
\[
P_1,P_2,\ldots,P_T.
\]
\ozn{$t$ -- numer sesji; $T$ -- liczba sesji; $P_t>0$ -- poziom indeksu na zamknięciu sesji $t$.}
\end{block}
\begin{center}
\begin{tabular}{lrrr}
\toprule Sesja & 1 & 2 & 3\\\midrule
Poziom indeksu (pkt) & $20\,000$ & $20\,200$ & $20\,100$\\\bottomrule
\end{tabular}
\end{center}
\wniosek{1. Znaczenie kolejności}{Kolejność obserwacji pozwala opisać zmiany indeksu w czasie. Tabela zawiera dane przykładowe.}
\zrodla{\przypis{fpp}}
''', 3)

slide('Prosta stopa zwrotu', r'''
\begin{block}{Definicja 2. Prosta stopa zwrotu (Simple Return) \odn{cont}}
Dla dodatnich poziomów indeksu $P_{t-1}$ i $P_t$ definiujemy
\[
R_t=\frac{P_t-P_{t-1}}{P_{t-1}}=\frac{P_t}{P_{t-1}}-1.
\]
\ozn{$t$ -- bieżąca sesja; $P_t$ -- bieżące zamknięcie; $P_{t-1}$ -- poprzednie zamknięcie; $R_t$ -- względna zmiana poziomu indeksu.}
\end{block}
\textbf{Przykład.} Dla zmiany z $20\,000$ do $20\,200$ pkt
\[
R_t=\frac{200}{20\,000}=0{,}01=1\%.
\]
\wniosek{2. Interpretacja}{Prosta stopa zwrotu podaje względną zmianę indeksu. W przykładzie indeks wzrósł o $1\%$.}
\zrodla{\przypis{cont}}
''', 4)

slide('Logarytmiczna stopa zwrotu', r'''
\begin{block}{Definicja 3. Logarytmiczna stopa zwrotu (Log Return) \odn{cont}}
Dla $P_{t-1},P_t>0$ definiujemy
\[
r_t=\ln\frac{P_t}{P_{t-1}}=\ln P_t-\ln P_{t-1}=\ln(1+R_t).
\]
\ozn{$r_t$ -- zwrot logarytmiczny; $R_t$ -- zwrot prosty; $P_t,P_{t-1}$ -- kolejne zamknięcia; $\ln$ -- logarytm naturalny.}
\end{block}
\textbf{Zależność odwrotna.} $R_t=e^{r_t}-1$. Dla $R_t=1\%$ mamy
$r_t=\ln(1{,}01)\approx0{,}00995$.
\wniosek{3. Kierunek zmiany}{Logarytm jest rosnący, więc $r_t$ i $R_t$ mają ten sam znak. Obie miary wskazują ten sam kierunek zmiany.}
\zrodla{\przypis{cont}}
''', 5)

slide('Łączenie zwrotów z kilku sesji', r'''
\begin{block}{Twierdzenie 1. Addytywność zwrotów logarytmicznych \odn{cont}}
Jeśli $P_a,\ldots,P_b>0$ oraz $a<b$, to
\[
\sum_{j=a+1}^{b}r_j=\ln\frac{P_b}{P_a}.
\]
\ozn{$a,b$ -- sesja początkowa i końcowa; $j$ -- indeks sesji; $r_j=\ln(P_j/P_{j-1})$; $\sum$ -- suma.}
\end{block}
\begin{dowod}
W sumie $\sum_{j=a+1}^{b}(\ln P_j-\ln P_{j-1})$ wyrazy pośrednie się redukują.
Pozostaje $\ln P_b-\ln P_a=\ln(P_b/P_a)$.
\end{dowod}
\wniosek{4. Zwrot za cały okres}{Zwroty logarytmiczne dodajemy. Zwrot prosty za ten sam okres wynosi
$\displaystyle \frac{P_b}{P_a}-1=\exp\!\left(\sum_{j=a+1}^{b}r_j\right)-1$.}
\zrodla{\przypis{cont}}
''', 6)

slide('Słaba stacjonarność i autokorelacja', r'''
\begin{block}{Definicja 4. Słaba stacjonarność (Weak Stationarity) \odn{fpp}}
Proces $(X_t)$ o skończonych drugich momentach jest słabo stacjonarny,
gdy dla wszystkich dopuszczalnych $t,k$
\[
\mathbb E[X_t]=\mu,\qquad \operatorname{Cov}(X_t,X_{t-k})=\gamma(k).
\]
Dla $\gamma(0)>0$ autokorelacja wynosi $\rho(k)=\gamma(k)/\gamma(0)$.
\ozn{$X_t$ -- zmienna procesu w chwili $t$; $\mu$ -- stała średnia; $k$ -- opóźnienie;
$\mathbb E$ -- wartość oczekiwana; $\operatorname{Cov}$ -- kowariancja;
$\gamma(k)$ -- autokowariancja; $\gamma(0)$ -- wariancja; $\rho(k)$ -- autokorelacja (Autocorrelation).}
\end{block}
\wniosek{5. Co sprawdzić w danych}{Średnia i wariancja są stałe, a zależność liniowa zależy od odstępu między obserwacjami. W danych trzeba sprawdzić zasadność tego założenia.}
\zrodla{\przypis{fpp}}
''', 7)

slide('Spacer losowy i jego przyrosty', r'''
\begin{block}{Twierdzenie 2. Wariancja spaceru losowego (Random Walk) \odn{fpp}}
Niech $X_0$ będzie stałe i $X_t=X_{t-1}+\varepsilon_t$ dla $t\ge1$.
Jeśli $\varepsilon_t$ są niezależne i jednakowo rozłożone,
$\mathbb E[\varepsilon_t]=0$ oraz $\operatorname{Var}(\varepsilon_t)=\sigma^2>0$, to
\[
\operatorname{Var}(X_t)=t\sigma^2,\qquad \Delta X_t=\varepsilon_t.
\]
\ozn{$X_t$ -- poziom procesu; $X_0$ -- wartość początkowa;
$\varepsilon_t$ -- losowa innowacja; $\sigma^2$ -- jej wariancja;
$\Delta X_t=X_t-X_{t-1}$ -- przyrost.}
\end{block}
\begin{dowod}
$X_t=X_0+\sum_{j=1}^{t}\varepsilon_j$. Niezależność daje
$\operatorname{Var}(X_t)=\sum_{j=1}^{t}\sigma^2=t\sigma^2$.
Przyrosty mają średnią $0$, wariancję $\sigma^2$ i zerowe kowariancje dla różnych chwil.
\end{dowod}
\wniosek{6. Wybór analizowanej wielkości}{Poziom tego procesu jest niestacjonarny, a jego przyrosty są słabo stacjonarne.}
\zrodla{\przypis{fpp}}
''', 8)

slide('Wskaźnik siły względnej', r'''
\begin{block}{Definicja 5. Wskaźnik siły względnej (Relative Strength Index, RSI) \odn{wilder}\odn{aaii}}
Dla $\Delta P_t=P_t-P_{t-1}$ przyjmujemy $U_t=\max(\Delta P_t,0)$ i $D_t=\max(-\Delta P_t,0)$.
\[
A_t=\frac{(n-1)A_{t-1}+U_t}{n},\quad
B_t=\frac{(n-1)B_{t-1}+D_t}{n},\quad
\mathrm{RSI}_t=100\frac{A_t}{A_t+B_t}.
\]
Wzór RSI stosujemy dla $A_t+B_t>0$. Wartości początkowe to średnie
z pierwszych $n$ zmian, zwykle $n=14$.
\ozn{$U_t,D_t$ -- wielkość wzrostu i spadku; $A_t,B_t$ -- ich wygładzone wartości;
$n$ -- okres wygładzania; $P_t$ -- zamknięcie. Dla $A_t=B_t=0$ przyjmuję umownie RSI $=50$.}
\end{block}
\wniosek{7. Odczyt RSI}{Dla $A_t=30$ i $B_t=10$ mamy RSI $=75$. Wygładzone wzrosty stanowią wtedy $75\%$ łącznej wielkości wzrostów i spadków.}
\zrodla{\przypis{wilder}\przypis{aaii}}
''', 9)

slide('Wskaźnik impetu i względna stopa zmiany', r'''
\begin{block}{Definicja 6. Impet (Momentum) i stopa zmiany (Rate of Change) \odn{talib}}
Dla dodatnich $P_t,P_{t-n}$ i całkowitego $n\ge1$ definiujemy
\[
\mathrm{MOM}_{t,n}=P_t-P_{t-n},\qquad
\mathrm{ROC}_{t,n}=100\left(\frac{P_t}{P_{t-n}}-1\right).
\]
\ozn{$n$ -- liczba sesji wstecz; $P_t$ -- bieżące zamknięcie;
$P_{t-n}$ -- zamknięcie sprzed $n$ sesji; MOM -- zmiana w punktach;
ROC -- wartość w skali procentowej.}
\end{block}
\textbf{Przykład.} $P_{t-10}=20\,000$, $P_t=20\,400$ dają
$\mathrm{MOM}_{t,10}=400$ pkt i $\mathrm{ROC}_{t,10}=2$, czyli $2\%$.
\wniosek{8. Związek ze zwrotem logarytmicznym}{Ten sam ROC otrzymujemy ze wzoru
$\displaystyle 100\left[\exp\!\left(\sum_{j=t-n+1}^{t}r_j\right)-1\right]$.}
\zrodla{\przypis{talib}}
''', 10)

slide('Zbieżność i rozbieżność średnich ruchomych', r'''
\begin{block}{Definicja 7. MACD (Moving Average Convergence Divergence) \odn{fidelitymacd}}
Dla średniej wykładniczej (Exponential Moving Average, EMA)
\[
E_{n,t}(Z)=\alpha_n Z_t+(1-\alpha_n)E_{n,t-1}(Z),\quad \alpha_n=\frac{2}{n+1},
\]
standardowe parametry MACD dają
\[
\mathrm{MACD}_t=E_{12,t}(P)-E_{26,t}(P),\quad
S_t=E_{9,t}(\mathrm{MACD}),\quad H_t=\mathrm{MACD}_t-S_t.
\]
\ozn{$Z_t$ -- wygładzana obserwacja; $n$ -- parametr okresu; $\alpha_n$ -- waga nowej obserwacji;
$P_t$ -- zamknięcie; $S_t$ -- linia sygnału; $H_t$ -- histogram.
Początek każdej EMA ustalam jako średnią z pierwszych $n$ dostępnych wartości.}
\end{block}
\wniosek{9. Interpretacja}{Dodatni MACD oznacza, że szybka EMA jest powyżej wolnej. Dla MACD $=80$ pkt i $S_t=60$ pkt histogram wynosi $20$ pkt.}
\zrodla{\przypis{fidelitymacd}}
''', 11)

slide('Od szeregu do prognozy kierunku', r'''
\begin{block}{Określenie 1. Cechy i etykieta w przyjętym badaniu}
Po zamknięciu sesji $t$ budujemy
\[
\mathbf x_t=(r_t,\ldots,r_{t-L+1},s_{t,L}),\qquad
y_t=\ind{R_{t+1}>0},\qquad \widehat y_t=\ind{q_t\ge\tau},\quad q_t=f(\mathbf x_t).
\]
\ozn{$\mathbf x_t$ -- wektor cech; $L\ge2$ -- długość okna;
$s_{t,L}$ -- odchylenie standardowe ostatnich $L$ zwrotów;
$R_{t+1}$ -- zwrot prosty następnej sesji;
$y_t$ -- etykieta rzeczywista; $q_t$ -- ocena modelu; $f$ -- model;
$\tau$ -- próg; $\widehat y_t$ -- prognozowana klasa;
$\mathbf1\{A\}$ -- $1$, gdy warunek $A$ zachodzi, i $0$ w przeciwnym razie.}
\end{block}
\wniosek{10. Informacja dostępna przy prognozie}{Cechy mogą obejmować również RSI, MOM i MACD. Wartość $y_t$ poznajemy po kolejnej sesji; $y_t=0$ obejmuje spadek i brak zmiany.}
\zrodla{Konstrukcja cech i etykiety -- założenia badania własnego.}
''', 12)

slide('Walidacja chronologiczna', r'''
\begin{block}{Procedura 1. Walidacja krok po kroku (Walk-Forward Validation) \odn{fpp}}
Po zamknięciu sesji $t$ uczymy model na znanych etykietach
\[
\mathcal D_t=\{(\mathbf x_i,y_i):i_0\le i\le t-1\},\qquad
q_t=f_{\mathcal D_t}(\mathbf x_t),\quad \widehat y_t=\ind{q_t\ge\tau}.
\]
Następnie po sesji $t+1$ sprawdzamy prognozę i przesuwamy punkt oceny.
\ozn{$\mathcal D_t$ -- zbiór uczący; $i_0$ -- początek treningu; $i$ -- indeks przykładu;
$f_{\mathcal D_t}$ -- wyuczony model; $\mathbf x_t$ -- bieżące cechy; $q_t$ -- ocena;
$\tau$ -- próg; $y_i=\mathbf1\{R_{i+1}>0\}$ -- etykieta.}
\end{block}
\wniosek{11. Warunek oceny}{Przy prognozowaniu używamy informacji znanej do chwili $t$. Hiperparametry i próg dobieramy chronologicznie przed końcowym testem.}
\zrodla{\przypis{fpp}}
''', 13)

slide('Las losowy', r'''
\begin{block}{Definicja 8. Las losowy (Random Forest) -- głosowanie \odn{breiman}}
Dla drzew klasyfikacyjnych $h_b(\mathbf x)\in\{0,1\}$ określamy
\[
q_{\mathrm{RF}}(\mathbf x)=\frac1B\sum_{b=1}^{B}h_b(\mathbf x),\qquad
\widehat y_{\mathrm{RF}}=\ind{q_{\mathrm{RF}}\ge\tau}.
\]
Drzewa uczymy na próbach losowanych ze zwracaniem (bootstrap).
Przy każdym podziale losujemy podzbiór rozważanych cech.
\ozn{$B\ge1$ -- liczba drzew; $b$ -- indeks drzewa; $\mathbf x$ -- cechy;
$h_b$ -- głos drzewa; $q_{\mathrm{RF}}$ -- udział głosów za wzrostem;
$\tau\in(0,1)$ -- próg decyzji.}
\end{block}
\wniosek{12. Agregacja prognoz}{Dla $70$ głosów za wzrostem na $100$ drzew ocena wynosi $0{,}70$. Przy progu $0{,}5$ prognozujemy wzrost.}
\zrodla{\przypis{breiman}}
''', 14)

slide('XGBoost i funkcja celu', r'''
\begin{block}{Definicja 9. Model addytywny XGBoost \odn{chen}}
W kroku $m$ dodajemy drzewo $f_m$ do wyniku $F_{m-1}$
\[
F_m(\mathbf x)=F_{m-1}(\mathbf x)+\eta f_m(\mathbf x).
\]
Przed zmniejszeniem kroku przez $\eta$ dobór drzewa opiera się na celu
\[
\mathcal L_m=\sum_i\ell\!\left(y_i,F_{m-1}(\mathbf x_i)+f_m(\mathbf x_i)\right)
+\gamma J+\frac\lambda2\sum_{j=1}^{J}w_j^2,
\quad \ell(y,z)=\ln(1+e^z)-yz.
\]
\ozn{$m$ -- krok uczenia; $i$ -- obserwacja; $y_i\in\{0,1\}$ -- etykieta;
$\mathbf x_i$ -- cechy; $z$ -- wynik modelu; $\ell$ -- strata logistyczna;
$J$ -- liczba liści; $w_j$ -- waga liścia $j$; $\gamma,\lambda\ge0$ -- parametry kar;
$\eta\in(0,1]$ -- tempo uczenia.}
\end{block}
\wniosek{13. Uczenie modelu}{Nowe drzewo koryguje dotychczasowy wynik. Funkcja celu uwzględnia stratę oraz kary za liczbę liści i wielkość wag.}
\zrodla{\przypis{chen}}
''', 15)

slide('Przybliżenie Taylora w XGBoost', r'''
\begin{block}{Twierdzenie 3. Rozwinięcie straty logistycznej \odn{chen}}
Dla ustalonego $y_i\in\{0,1\}$, skończonego $z_i$ i $d_i\to0$
\[
\begin{aligned}
\ell(y_i,z_i+d_i)&=\ell(y_i,z_i)+g_i d_i+\tfrac12 h_i d_i^2+O(d_i^3),\\
g_i&=p_i-y_i,\quad h_i=p_i(1-p_i),\quad p_i=\sigma(z_i).
\end{aligned}
\]
\ozn{$\ell(y,z)=\ln(1+e^z)-yz$; $z_i=F_{m-1}(\mathbf x_i)$ -- dotychczasowy wynik;
$d_i=f_m(\mathbf x_i)$ -- poprawka; $\sigma(z)=1/(1+e^{-z})$ -- sigmoida;
$p_i$ -- ocena prawdopodobieństwa; $g_i,h_i$ -- pochodne po $z$;
$O(d_i^3)$ -- reszta ograniczona przez stałą razy $|d_i|^3$ w pobliżu zera.}
\end{block}
\begin{dowod}
Strata jest gładka; różniczkowanie daje $\ell'_z=\sigma(z)-y_i$ oraz
$\ell''_{zz}=\sigma(z)(1-\sigma(z))$. Stosujemy wzór Taylora drugiego rzędu.
\end{dowod}
\wniosek{14. Znaczenie przybliżenia}{Pierwsza i druga pochodna pozwalają ocenić wpływ nowego drzewa na stratę. XGBoost pomija resztę w przybliżonym celu.}
\zrodla{\przypis{chen}}
''', 16)

slide('Optymalna waga liścia XGBoost', r'''
\begin{block}{Lemat 1. Minimum funkcji celu w ustalonym liściu \odn{chen}}
Jeśli $H_j+\lambda>0$, funkcję $Q_j(w)=G_jw+\tfrac12(H_j+\lambda)w^2$
minimalizuje jednoznacznie
\[
w_j^*=-\frac{G_j}{H_j+\lambda},\qquad
G_j=\sum_{i\in I_j}g_i,\quad H_j=\sum_{i\in I_j}h_i.
\]
\ozn{$j$ -- liść; $I_j$ -- indeksy obserwacji w liściu; $g_i,h_i$ -- pochodne straty;
$G_j,H_j$ -- ich sumy; $w$ -- waga liścia; $w_j^*$ -- waga optymalna;
$\lambda\ge0$ -- parametr regularyzacji; $Q_j$ -- przybliżony cel dla liścia.}
\end{block}
\begin{dowod}
$Q_j'(w)=G_j+(H_j+\lambda)w=0$ daje podaną wagę.
Ponieważ $Q_j''(w)=H_j+\lambda>0$, jest to jedyne minimum.
\end{dowod}
\wniosek{15. Rola regularyzacji}{Przy ustalonym liściu i tych samych $G_j,H_j$ większa $\lambda$ zmniejsza $|w_j^*|$, gdy $G_j\ne0$. Dla $G_j=0$ waga wynosi $0$.}
\zrodla{\przypis{chen}}
''', 17)

slide('Miary jakości prognozy kierunku', r'''
\begin{block}{Definicja 10. Trafność, precyzja, czułość i miara $F_1$ \odn{sklearn}}
\[
\text{Trafność}=\frac{TP+TN}{N},\quad
\text{Precyzja}=\frac{TP}{TP+FP},\quad
\text{Czułość}=\frac{TP}{TP+FN},\quad
F_1=\frac{2TP}{2TP+FP+FN}.
\]
\ozn{Trafność (Accuracy); precyzja (Precision); czułość (Recall);
$TP,TN$ -- trafne klasyfikacje wzrostu i pozostałych sesji;
$FP$ -- fałszywe prognozy wzrostu; $FN$ -- pominięte wzrosty;
$N$ -- liczba prognoz. Wymagamy dodatnich mianowników.}
\end{block}
\begin{block}{Definicja 11. Pole pod krzywą ROC (Area Under the Curve, AUC) \odn{hanley}}
\vspace{-2mm}
\[
\mathrm{AUC}=\mathbb P(S^+>S^-)+\tfrac12\mathbb P(S^+=S^-).
\]
\ozn{$S^+,S^-$ -- niezależnie losowane oceny odpowiednio z klasy wzrostowej i pozostałej; $\mathbb P$ -- prawdopodobieństwo.}
\end{block}
\wniosek{16. Dwa aspekty oceny}{Miary klasyfikacji oceniają decyzje przy progu, a AUC ocenia porządkowanie ocen.}
\zrodla{\przypis{sklearn}\przypis{hanley}}
''', 18)

slide('Sygnał, wykonanie i koszty', r'''
\begin{block}{Założenie 1. Uproszczony test historyczny (Backtest)}
Po zamknięciu sesji $t$ ustalamy $a_t=\ind{q_t\ge\tau}$.
Pozycja obowiązuje od otwarcia $t+1$ do otwarcia $t+2$
\[
R_t^{\mathrm{exec}}=\frac{O_{t+2}}{O_{t+1}}-1,\qquad
u_t=a_tR_t^{\mathrm{exec}}-c|a_t-a_{t-1}|.
\]
Zakładamy $O_t>0$, $a_0=0$, $0\le c<1$, zwrot gotówki $0$ oraz $1+u_t>0$.
\ozn{$q_t$ -- ocena modelu; $\tau$ -- próg; $a_t\in\{0,1\}$ -- gotówka lub pozycja;
$O_t$ -- poziom otwarcia; $R_t^{\mathrm{exec}}$ -- zwrot w okresie utrzymywania pozycji;
$u_t$ -- zwrot po kosztach; $c$ -- koszt zmiany pozycji jako ułamek kapitału.}
\end{block}
\wniosek{17. Moment realizacji}{Decyzję realizujemy na kolejnym otwarciu. Koszt pojawia się przy zmianie pozycji. Prognozę i wynik transakcji oceniamy według wskazanych okresów.}
\zrodla{Model ekspozycji i kosztów -- założenia badania własnego.}
''', 19)

slide("Kapitał, obsunięcie i wskaźnik Sharpe'a", r'''
\begin{block}{Definicja 12. Kapitał i maksymalne obsunięcie (Maximum Drawdown)}
Dla $V_0>0$ i $1+u_t>0$ określamy
\[
V_t=V_{t-1}(1+u_t),\quad M_t=\max_{0\le j\le t}V_j,\quad
\mathrm{MDD}=\max_{0\le t\le N}\left(1-\frac{V_t}{M_t}\right).
\]
\ozn{$V_t$ -- kapitał; $u_t$ -- zwrot netto; $M_t$ -- dotychczasowy szczyt;
$N$ -- liczba okresów; MDD -- maksymalne obsunięcie.}
\end{block}
\begin{block}{Definicja 13. Wskaźnik Sharpe'a (Sharpe Ratio) \odn{sharpe}}
\(\displaystyle\widehat S=\frac{\bar d}{s_d},\qquad d_t=u_t-r_{f,t},\quad s_d>0.\)
\ozn{$r_{f,t}$ -- stopa wolna od ryzyka; $d_t$ -- nadwyżka zwrotu;
$\bar d,s_d$ -- jej średnia i odchylenie z próby. Miara dla jednego okresu.}
\end{block}
\wniosek{18. Ocena strategii}{Porównujemy zwrot, obsunięcie i wskaźnik Sharpe'a dla tej samej częstotliwości danych.}
\zrodla{\przypis{sharpe}}
''', 20)

slide('Trafność prognozy a wynik strategii', r'''
\begin{block}{Stwierdzenie 1. Trafność nie wyznacza zwrotu strategii}
Dwie reguły o tej samej trafności mogą dać różne zwroty strategii.
Rozważmy zwroty $+1\%,+1\%,-10\%$ oraz etykiety $(1,1,0)$.
Przyjmujemy pozycję dla prognozy $1$, gotówkę dla $0$ i koszty $0$.
\ozn{Prognozy i transakcje dotyczą tych samych trzech okresów; $1$ -- wzrost, $0$ -- pozostałe zmiany. Jest to przykład rachunkowy.}
\end{block}
\begin{dowod}
\begin{center}
\begin{tabular}{lcc}
\toprule Prognozy & Trafność & Zwrot strategii\\\midrule
$(1,1,1)$ & $2/3$ & $1{,}01^2\cdot0{,}90-1=-8{,}191\%$\\
$(0,1,0)$ & $2/3$ & $1{,}01-1=1\%$\\\bottomrule
\end{tabular}
\end{center}
\end{dowod}
\wniosek{19. Wniosek do pracy}{Obok trafności trzeba ocenić wielkość zwrotów, zajęte pozycje, koszty i ryzyko strategii.}
\hyperlink{pytania-koncowe}{\beamergotobutton{Przejdź do pytań}}
\zrodla{Przykład i rachunek własny.}
''', 21)

# Dodatkowe slajdy pozostają dostępne do dyskusji po wystąpieniu.
appendix_start = len(frames)
slide('Przybliżenie zwrotu logarytmicznego', r'''
\begin{block}{Twierdzenie 4. Przybliżenie i nierówność dla logarytmu}
Dla $R\to0$ oraz, w drugiej zależności, dla każdego $R>-1$
\[
\ln(1+R)=R-\frac{R^2}{2}+O(R^3),\qquad \ln(1+R)\le R.
\]
\ozn{$R$ -- zwrot prosty; $\ln(1+R)$ -- zwrot logarytmiczny;
$O(R^3)$ -- reszta ograniczona przez stałą razy $|R|^3$ w pobliżu zera.}
\end{block}
\begin{dowod}
Pierwsza zależność wynika ze wzoru Taylora.
Dla $g(R)=R-\ln(1+R)$ mamy $g'(R)=R/(1+R)$.
Funkcja maleje na $(-1,0)$ i rośnie na $(0,\infty)$, więc jej minimum to $g(0)=0$.
\end{dowod}
\wniosek{20. Małe zmiany}{Dla małych zwrotów $r\approx R$. Różnica $R-r$ jest w pierwszym przybliżeniu równa $R^2/2$.}
\zrodla{Wyprowadzenie własne na podstawie wzoru Taylora.}
''', 22, 't,label=poczatek-dodatku')

slide('Średnia, zmienność i kształt rozkładu', r'''
\begin{block}{Definicja 14. Charakterystyki empiryczne zwrotów \odn{cont}}
Dla $n>1$ obserwacji $r_1,\ldots,r_n$ definiujemy
\[
\bar r=\frac1n\sum_{t=1}^{n}r_t,\quad
s_r=\sqrt{\frac1{n-1}\sum_{t=1}^{n}(r_t-\bar r)^2},\quad
m_j=\frac1n\sum_{t=1}^{n}(r_t-\bar r)^j.
\]
Dla $m_2>0$ skośność wynosi $m_3/m_2^{3/2}$, a nadmiar kurtozy $m_4/m_2^2-3$.
\ozn{$n$ -- liczba obserwacji; $t$ -- indeks czasu; $\bar r$ -- średnia;
$s_r$ -- odchylenie standardowe z próby; $m_j$ -- empiryczny moment centralny rzędu $j$.}
\end{block}
\wniosek{21. Opis danych}{Średnia i odchylenie opisują poziom i rozrzut zwrotów. Skośność i kurtoza uzupełniają opis kształtu ich rozkładu.}
\zrodla{\przypis{cont}}
''', 23)

slide('Zależność wielkości kolejnych zmian', r'''
\begin{block}{Obserwacja 1. Skupianie się zmienności (Volatility Clustering) \odn{cont}}
W finansowych szeregach zwrotów duże zmiany często występują seriami.
Możliwa jest mała autokorelacja zwrotów przy wyraźniejszej autokorelacji ich modułów
\[
\widehat\rho_r(k)\qquad\text{oraz}\qquad \widehat\rho_{|r|}(k).
\]
\ozn{$r_t$ -- zwrot; $|r_t|$ -- wielkość zmiany; $k$ -- opóźnienie;
$\widehat\rho_r,\widehat\rho_{|r|}$ -- empiryczne autokorelacje odpowiednich szeregów.}
\end{block}
\wniosek{22. Sprawdzenie dla NASDAQ-100}{W badaniu porównamy obie autokorelacje. Regularność opisana w literaturze wymaga sprawdzenia na analizowanych danych.}
\zrodla{\przypis{cont}}
''', 24)

slide('Rozszerzony test Dickeya--Fullera', r'''
\begin{block}{Określenie 2. Test ADF (Augmented Dickey--Fuller) \odn{df}\odn{sd}}
Dla specyfikacji ze stałą i bez trendu rozważamy regresję
\[
\Delta X_t=\alpha+\delta X_{t-1}+\sum_{j=1}^{p}\phi_j\Delta X_{t-j}+e_t,
\qquad H_0:\delta=0.
\]
Hipoteza $H_0$ oznacza pierwiastek jednostkowy. Alternatywą $H_1$ jest
stacjonarność szeregu wokół stałej średniej przy stabilności modelu.
\ozn{$X_t$ -- badany szereg; $\Delta X_t=X_t-X_{t-1}$; $\alpha$ -- stała;
$\delta,\phi_j$ -- współczynniki; $p$ -- liczba opóźnionych różnic; $e_t$ -- błąd;
$H_0,H_1$ -- hipoteza zerowa i alternatywna.}
\end{block}
\wniosek{23. Interpretacja testu}{Stosujemy wartości krytyczne ADF właściwe dla wybranej specyfikacji. Brak odrzucenia $H_0$ pozostawia kwestię stacjonarności otwartą.}
\zrodla{\przypis{df}\przypis{sd}}
''', 25)

slide('Drzewo klasyfikacyjne i indeks Giniego', r'''
\begin{block}{Definicja 15. Niejednorodność węzła \odn{cart}}
Dla binarnych klas o udziałach $p_0(A),p_1(A)$ w węźle $A$
\[
G(A)=1-\sum_{c=0}^{1}p_c(A)^2=2p_1(A)(1-p_1(A)).
\]
Przy podziale na niepuste $A_L,A_R$ zmniejszenie niejednorodności wynosi
\[
\Delta G=G(A)-\frac{|A_L|}{|A|}G(A_L)-\frac{|A_R|}{|A|}G(A_R).
\]
\ozn{$p_c(A)$ -- udział klasy $c$; $A_L,A_R$ -- lewy i prawy węzeł potomny;
$|A|$ -- liczba obserwacji; $G$ -- indeks Giniego; $\Delta G$ -- poprawa po podziale.}
\end{block}
\wniosek{24. Wybór podziału}{Drzewo może wybierać podział o największej $\Delta G$. Indeks wynosi $0$ dla jednej klasy i $1/2$ przy równych udziałach obu klas.}
\zrodla{\przypis{cart}}
''', 26)

slide('Wariancja średniej z ocen drzew', r'''
\begin{block}{Lemat 2. Uśrednianie skorelowanych ocen \odn{breiman}}
Niech $B\ge2$, $\operatorname{Var}(Z_b)=v>0$ i
$\operatorname{Corr}(Z_b,Z_c)=\rho$ dla wszystkich $b\ne c$. Wówczas
\[
\operatorname{Var}\!\left(\frac1B\sum_{b=1}^{B}Z_b\right)
=v\left(\rho+\frac{1-\rho}{B}\right).
\]
\ozn{$B$ -- liczba ocen; $Z_b$ -- ocena drzewa $b$; $v$ -- wspólna wariancja;
$\rho$ -- wspólna korelacja par ocen; $\operatorname{Var},\operatorname{Corr}$ -- wariancja i korelacja.}
\end{block}
\begin{dowod}
Wariancja sumy ma $B$ składników $v$ oraz $B(B-1)$ składników kowariancji $\rho v$.
Po podzieleniu przez $B^2$ dostajemy $(Bv+B(B-1)\rho v)/B^2$ i podany wzór.
\end{dowod}
\wniosek{25. Znaczenie zależności}{Przy $\rho=0$ wariancja średniej wynosi $v/B$. Przy stałym dodatnim $\rho$ i rosnącym $B$ dąży do $v\rho$.}
\zrodla{Rachunek własny dla modelu ocen o jednakowych wariancjach i korelacjach. Por. \przypis{breiman}}
''', 27)

# Dostęp do pytań bez przechodzenia przez slajdy dodatkowe.
notes[28] = notes[28].replace('$H_j$ plus lambda', '$H_j$ plus lambda')
slide('Dziękuję za uwagę', r'''
\begin{block}{Pytania do dyskusji}
\begin{enumerate}
\item Dlaczego w chwili $t$ ostatnia znana etykieta ma indeks $t-1$?
\item Jak parametr $\lambda$ wpływa na optymalną wagę liścia XGBoost?
\item Jak dwie strategie o takiej samej trafności mogą uzyskać różne stopy zwrotu?
\end{enumerate}
\end{block}
\medskip
\hyperlink{poczatek-dodatku}{\beamergotobutton{Otwórz dodatek}}
''', 28, 't,label=pytania-koncowe')

# Aktualizacja oznaczeń w skrypcie mówionym.
for i, frame in enumerate(frames):
    if i in (12,13,19):
        frame = frame.replace('$s_t$', '$q_t$')
    if i == 11:
        frame = frame.replace('średnią z dziewięciu okresów', 'średnią wykładniczą o parametrze dziewięciu okresów')
    if i == 6:
        frame = frame.replace('7. Lemat 1.', '7. Twierdzenie 1.')
    if i == 16:
        frame = frame.replace('17. XGBoost: przybliżenie Taylora', '17. Twierdzenie 3. Rozwinięcie Taylora')
    if i == 17:
        frame = frame.replace('18. Lemat 2.', '18. Lemat 1.')
        frame = frame.replace('minus $G_j$ podzielone przez $H_j$ plus lambda', 'minus $G_j$ podzielone przez sumę $H_j$ i lambdy')
    if i == 27:
        frame = frame.replace('6. Lemat 3.', '6. Lemat 2.')
    frames[i] = frame

document = preamble + '\n' + references + '\n' + reference_numbers + '\n' + r'\begin{document}' + '\n\n'
document += '\n\n'.join(frames[:appendix_start]) + '\n\n% Materiał dodatkowy do dyskusji\n'
document += '\n\n'.join(frames[appendix_start:]) + '\n\n' + r'\end{document}' + '\n'
# Kopia robocza dotychczasowego pliku umożliwia porównanie zmian.
backup = root / 'tmp/prezentacja_przed_zmiana_stylu.tex'
if not backup.exists():
    shutil.copy2(root / 'prezentacja_nasdaq100.tex', backup)
(root / 'prezentacja_nasdaq100.tex').write_text(document, encoding='utf-8')
print(f'Zapisano {len(frames)} slajdów; {len(reference_keys)} źródeł.')
