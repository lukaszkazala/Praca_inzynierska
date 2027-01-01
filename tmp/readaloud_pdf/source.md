# Skrypt do przeczytania — NASDAQ-100

Wersja obejmuje wszystkie 31 slajdów. Nagłówki służą do orientacji; treść pod nimi można przeczytać słowo w słowo. Wyjaśnienia symboli i przejścia są częścią wypowiedzi. Czas orientacyjny: 15–20 minut, zależnie od tempa i pauz. Skrypt obejmuje również odpowiedzi na trzy pytania na slajdzie 29.

**Slajd 1. Strona tytułowa**

Dzień dobry. Nazywam się Łukasz Kazała. Tematem mojej pracy jest analiza efektywności algorytmów uczenia maszynowego w prognozowaniu szeregów czasowych na przykładzie strategii inwestycyjnej dla indeksu NASDAQ-100. W tej prezentacji przedstawię podstawy matematyczne badania. Pokażę, jak opisujemy zmiany indeksu, jak przygotowujemy prognozę i jak sprawdzamy jej znaczenie dla wyniku strategii.

**Slajd 2. Plan prezentacji**

Na tym slajdzie widzimy plan prezentacji. Zacznę od szeregu czasowego oraz stóp zwrotu. Następnie omówię wybrane wskaźniki i dwa modele: las losowy oraz XGBoost. Później przejdę do oceny prognoz, kosztów i ryzyka strategii. Na końcu krótko uzupełnię część matematyczną i odpowiem na trzy pytania podsumowujące.

**Slajd 3. Cel i problem badawczy**

Celem pracy jest porównanie lasu losowego i XGBoost w przewidywaniu kierunku zmiany indeksu na następnej sesji. Interesują mnie dwa aspekty. Pierwszy to jakość samych prognoz. Porównam modele z regułą, która zawsze przewiduje najczęstszą klasę z danych uczących. Drugi aspekt to wynik strategii wykorzystującej te prognozy. Tutaj punktem odniesienia będzie kupno na początku badanego okresu i utrzymanie pozycji do końca. Dzięki temu ocena obejmie zarówno trafność przewidywania, jak i zmianę kapitału.

**Slajd 4. Szereg czasowy**

Tutaj mamy pierwszą definicję, czyli szereg czasowy. Jest to zbiór obserwacji uporządkowanych według czasu. W mojej pracy obserwacjami są poziomy indeksu na zamknięciu kolejnych sesji. Litera P oznacza poziom indeksu, a małe t numer sesji. W tabeli widzimy trzy przykładowe wartości: 20 tysięcy, 20 tysięcy 200 i 20 tysięcy 100 punktów. Z ich kolejności wynika, że indeks najpierw wzrósł, a później spadł. Numery przy definicjach wskazują źródła podane na slajdach i w bibliografii.

**Slajd 5. Prosta stopa zwrotu**

Na tym slajdzie pokazuję, jak zmianę poziomu indeksu wyrazić względnie. Służy do tego prosta stopa zwrotu, oznaczona dużym R. Patrząc na licznik, odejmujemy poprzedni poziom od bieżącego. Następnie dzielimy tę zmianę przez poprzedni poziom. W przykładzie wzrost z 20 tysięcy do 20 tysięcy 200 punktów daje 200 punktów zmiany. Po podzieleniu przez 20 tysięcy otrzymujemy jeden procent. Dodatni wynik oznacza wzrost, a ujemny spadek.

**Slajd 6. Logarytmiczna stopa zwrotu**

Drugi sposób opisu zmiany to zwrot logarytmiczny, oznaczony małym r. Tutaj dzielimy bieżący poziom przez poprzedni i obliczamy logarytm naturalny tego ilorazu. Symbol el en oznacza właśnie logarytm naturalny. Dla wzrostu o jeden procent otrzymujemy około 0,00995. Obie stopy zwrotu mają ten sam znak, więc wskazują ten sam kierunek zmiany. Przy małych zmianach ich wartości są zbliżone. Zaletą zwrotów logarytmicznych jest możliwość ich dodawania w czasie, co pokazuje następne twierdzenie.

**Slajd 7. Łączenie zwrotów z kilku sesji**

Patrząc na to twierdzenie, widzimy, że suma zwrotów logarytmicznych daje zwrot logarytmiczny za cały okres. Symbol sumy oznacza dodawanie kolejnych zwrotów. Litery a i b wskazują początek i koniec okresu. W dowodzie każdy zwrot zapisujemy jako różnicę dwóch logarytmów. Wartości pośrednie pojawiają się raz z plusem i raz z minusem, więc się redukują. Zostają tylko logarytmy poziomu końcowego i początkowego. Stąd wniosek: zwroty logarytmiczne dodajemy, a żeby uzyskać łączny zwrot prosty, obliczamy funkcję wykładniczą tej sumy i odejmujemy jeden.

**Slajd 8. Słaba stacjonarność i autokorelacja**

Tutaj przechodzimy do własności procesu. Słaba stacjonarność oznacza stałą średnią i wariancję oraz kowariancję zależną tylko od odstępu między obserwacjami. Symbol wartości oczekiwanej opisuje teoretyczną średnią, oznaczoną literą mi. Odstęp między obserwacjami oznaczamy przez k. Autokorelacja, czyli ro od k, opisuje ich liniową zależność. Na przykład dla k równego jeden porównujemy wartości oddalone o jedną sesję. Wniosek jest taki, że zasadność tych założeń trzeba sprawdzić dla analizowanych danych.

**Slajd 9. Spacer losowy i jego przyrosty**

Na tym slajdzie mamy przykład spaceru losowego. Bieżący poziom powstaje przez dodanie losowej zmiany epsilon do poprzedniej wartości. Zakładamy, że zmiany są niezależne, mają jednakowy rozkład, średnią zero i stałą dodatnią wariancję. W dowodzie rozwijamy poziom procesu jako sumę kolejnych zmian. Dzięki niezależności ich wariancje się dodają. Po t krokach otrzymujemy więc t razy sigma kwadrat. Wariancja poziomu rośnie z czasem, dlatego poziom jest niestacjonarny. Natomiast przyrosty przy tych założeniach są słabo stacjonarne. To pokazuje, dlaczego warto analizować zmiany szeregu.

**Slajd 10. Wskaźnik siły względnej RSI**

Teraz pokażę wskaźniki opisujące dotychczasowe zachowanie indeksu. Pierwszy to RSI. Tutaj U oznacza wielkość wzrostu, a D dodatnio zapisaną wielkość spadku. Następnie wygładzamy obie serie, otrzymując A i B. Wzory łączą poprzednią wygładzoną wartość z najnowszą zmianą. Najważniejszy jest ostatni ułamek: dzielimy wygładzone wzrosty przez sumę wygładzonych wzrostów i spadków, a wynik mnożymy przez sto. Dla A równego 30 i B równego 10 otrzymujemy RSI równe 75. Jest to udział wielkości wzrostów w tej sumie.

**Slajd 11. Wskaźnik impetu i względna stopa zmiany**

Tutaj mamy dwa sposoby porównania obecnego poziomu z poziomem sprzed n sesji. Wskaźnik MOM, czyli impet, podaje różnicę w punktach. ROC podaje zmianę w skali procentowej. W przykładzie poziom wzrósł z 20 tysięcy do 20 tysięcy 400 punktów. MOM wynosi więc 400 punktów, a ROC dwa procent. Dolny wzór pokazuje, że ten sam ROC możemy otrzymać również z sumy zwrotów logarytmicznych za ten okres.

**Slajd 12. Zbieżność i rozbieżność średnich ruchomych MACD**

MACD wykorzystuje dwie średnie wykładnicze. Taka średnia łączy najnowszą obserwację z poprzednią wartością średniej. Alfa określa wagę nowej obserwacji. W standardowym MACD odejmujemy wolniejszą średnią o parametrze 26 od szybszej o parametrze 12. Następnie wygładzamy otrzymaną linię MACD, tworząc linię sygnału S. Różnica między MACD a linią sygnału to histogram H. Gdy MACD wynosi 80 punktów, a sygnał 60, histogram wynosi 20. Dodatni MACD mówi nam, że szybsza średnia znajduje się powyżej wolniejszej.

**Slajd 13. Od szeregu do prognozy kierunku**

Mając opis danych, możemy przygotować wejście i odpowiedź dla modelu. Wektor x zawiera cechy, czyli informacje znane po zakończeniu sesji. Tutaj są to ostatnie zwroty oraz ich odchylenie standardowe. Można też dodać przedstawione wskaźniki. Etykieta y opisuje następną sesję: jeden oznacza wzrost, a zero spadek lub brak zmiany. Model wyznacza ocenę q, którą porównujemy z progiem tau. Gdy ocena osiąga próg, prognoza wynosi jeden. Daszek nad y oznacza prognozę. Rzeczywistą etykietę poznamy dopiero po następnej sesji.

**Slajd 14. Walidacja chronologiczna**

Tutaj mamy walidację krok po kroku, czyli walk-forward. Jej zadaniem jest odtworzenie kolejności wykonywania prognoz. Najpierw uczymy model na przykładach, których etykiety są już znane. Następnie prognozujemy kolejną sesję, sprawdzamy wynik i przesuwamy się dalej. D oznacza dostępny zbiór uczący. Kończy się on na etykiecie t minus jeden, ponieważ ta etykieta opisuje właśnie zakończoną sesję t. Etykieta t dotyczy jeszcze przyszłości. Również parametry modelu oraz próg decyzji dobieramy na wcześniejszych danych, przed końcowym testem.

**Slajd 15. Las losowy**

Pierwszy model to las losowy, czyli połączenie wielu drzew klasyfikacyjnych. W przedstawionej wersji każde drzewo głosuje za wzrostem albo za drugą klasą. B oznacza liczbę drzew, a h z indeksem b głos konkretnego drzewa. Sumujemy głosy za wzrostem i dzielimy przez ich liczbę. Gdy 70 ze 100 drzew wskazuje wzrost, ocena wynosi 0,70. Przy progu 0,5 daje to prognozę wzrostu. Różnorodność drzew uzyskujemy przez losowanie prób ze zwracaniem i losowanie podzbiorów cech przy podziałach.

**Slajd 16. XGBoost i funkcja celu**

Drugi model to XGBoost. Tutaj drzewa dodajemy kolejno, a każde wnosi poprawkę do dotychczasowego wyniku. Górny wzór mówi więc: poprzedni wynik plus poprawka pomnożona przez tempo uczenia eta. Dolny wzór opisuje dobór nowego drzewa przed zmniejszeniem jego wkładu przez eta. Łączy stratę logistyczną z dwiema karami. Gamma uwzględnia liczbę liści, a lambda wielkość ich wag. Liść jest końcowym węzłem przypisującym wynik obserwacjom. Dobierając drzewo, uwzględniamy zatem dopasowanie do etykiet oraz złożoność modelu.

**Slajd 17. Przybliżenie Taylora w XGBoost**

To twierdzenie wyjaśnia rachunek wykorzystywany przy dobieraniu kolejnego drzewa. Z oznacza dotychczasowy wynik, a d poprawkę. Rozwinięcie Taylora przybliża stratę po tej poprawce przez starą stratę, składnik liniowy i składnik kwadratowy. Małe g to pierwsza pochodna, opisująca początkowy kierunek zmiany straty. Małe h to druga pochodna, związana z krzywizną. Dowód polega na dwukrotnym różniczkowaniu straty logistycznej i podstawieniu do Taylora. Ostatnie oznaczenie, duże O, opisuje resztę, którą pomijamy w przybliżonym celu.

**Slajd 18. Optymalna waga liścia XGBoost**

Teraz patrzymy na jeden ustalony liść drzewa. Wszystkie jego obserwacje dostają tę samą poprawkę w. Duże G i H oznaczają sumy pierwszych i drugich pochodnych w tym liściu. Powstaje funkcja kwadratowa jednej wagi. W dowodzie obliczamy jej pochodną i przyrównujemy ją do zera. Po przekształceniu otrzymujemy wagę równą minus G podzielone przez sumę H i lambdy. Dodatnia druga pochodna potwierdza jedyne minimum. Z wniosku wynika, że przy tym samym liściu i tych samych G oraz H większa lambda zmniejsza wartość bezwzględną niezerowej wagi.

**Slajd 19. Miary jakości prognozy kierunku**

Tutaj mamy miary, którymi oceniamy prognozy. Trafność to udział wszystkich poprawnych odpowiedzi. Precyzja mówi, jaka część przewidzianych wzrostów rzeczywiście wystąpiła. Czułość pokazuje, jaką część rzeczywistych wzrostów wykryliśmy. F jeden łączy precyzję i czułość. Symbole TP i TN oznaczają trafienia, a FP i FN dwa rodzaje błędów. Niżej mamy AUC, które ocenia porządkowanie ocen. Porównujemy ocenę sesji wzrostowej z oceną sesji z drugiej klasy, a remis liczymy z połową wagi. Dzięki temu badamy kilka aspektów jakości modelu.

**Slajd 20. Sygnał, wykonanie i koszty**

Na tym slajdzie przechodzimy od prognozy do symulacji strategii. A równe jeden oznacza utrzymywanie pozycji, a zero pozostawanie w gotówce. Sygnał powstaje po zamknięciu sesji, a decyzję realizujemy na kolejnym otwarciu. Zwrot mierzymy do następnego otwarcia. Litera O oznacza poziom otwarcia. Od wyniku odejmujemy koszt c, kiedy pozycja się zmienia. Przy zachowaniu tej samej pozycji ten koszt wynosi zero. Etykieta prognozy dotyczy zmiany między zamknięciami, a wynik strategii wskazanego okresu między otwarciami. Te dwa okresy rozróżniamy w ocenie.

**Slajd 21. Kapitał, obsunięcie i wskaźnik Sharpe’a**

Tutaj oceniamy, co dzieje się z kapitałem. V oznacza jego wartość, a u zwrot po kosztach. Nowy kapitał to poprzedni kapitał pomnożony przez jeden plus u. M oznacza dotychczasowy szczyt kapitału. Maksymalne obsunięcie jest największym względnym spadkiem od takiego szczytu. Na przykład spadek z 10 tysięcy do 8 tysięcy oznacza 20 procent obsunięcia. Wskaźnik Sharpe’a dzieli średnią nadwyżkę zwrotu ponad stopę wolną od ryzyka przez jej odchylenie standardowe. Wyniki porównujemy dla tej samej częstotliwości danych.

**Slajd 22. Trafność prognozy a wynik strategii**

Ten przykład pokazuje, dlaczego sama trafność nie wystarcza. Mamy dwa wzrosty po jeden procent i jeden spadek o dziesięć procent. Obie reguły trafiają dwa razy na trzy. Pierwsza utrzymuje pozycję przez wszystkie okresy i traci około 8,2 procent. Druga utrzymuje ją tylko podczas jednego wzrostu i zyskuje jeden procent. Różnica wynika z uczestnictwa w dużym spadku. Wniosek jest więc taki, że oprócz liczby trafień trzeba sprawdzić wielkość zwrotów, pozycje, koszty i ryzyko. Teraz krótko uzupełnię część matematyczną.

**Slajd 23. Przybliżenie zwrotu logarytmicznego**

Tutaj wracamy do zależności między zwrotem prostym i logarytmicznym. Dla małych zmian są one zbliżone. Wzór Taylora pokazuje, że pierwsza poprawka do zwrotu prostego wynosi minus połowę jego kwadratu. Druga zależność jest nierównością dla każdego R większego od minus jeden. W dowodzie różnica obu stron maleje do zera, a potem rośnie. Jej minimum wynosi zero, co uzasadnia nierówność.

**Slajd 24. Średnia, zmienność i kształt rozkładu**

Na tym slajdzie mamy charakterystyki opisujące dane. R z kreską to średnia zwrotów. S oznacza odchylenie standardowe, czyli ich rozrzut wokół średniej. Momenty m powstają przez uśrednianie odpowiednich potęg odchyleń. Na ich podstawie obliczamy skośność i nadmiar kurtozy. Skośność opisuje asymetrię, a czwarta potęga w kurtozie nadaje dużą wagę dużym odchyleniom. Te miary uzupełniają opis analizowanych zwrotów.

**Slajd 25. Zależność wielkości kolejnych zmian**

Tutaj pokazuję zjawisko skupiania się zmienności. Oznacza ono, że duże zmiany mogą pojawiać się seriami, nawet jeśli mają różne znaki. Dlatego porównujemy autokorelację zwrotów i ich wartości bezwzględnych. Moduł usuwa znak i pozostawia wielkość zmiany. Daszek nad ro oznacza oszacowanie z danych. W badaniu trzeba sprawdzić, czy taka regularność występuje w analizowanym okresie NASDAQ-100.

**Slajd 26. Rozszerzony test Dickeya–Fullera**

Test ADF sprawdza hipotezę o pierwiastku jednostkowym. Bieżącą zmianę szeregu opisujemy przez stałą, poprzedni poziom oraz wcześniejsze zmiany. Duża delta przed X oznacza zmianę, a mała delta jest współczynnikiem regresji. Hipoteza zerowa zakłada, że ten współczynnik wynosi zero. Alternatywa dotyczy stacjonarności wokół stałej średniej przy założeniach tej specyfikacji. Stosujemy wartości krytyczne ADF. Brak odrzucenia hipotezy zerowej pozostawia kwestię stacjonarności otwartą.

**Slajd 27. Drzewo klasyfikacyjne i indeks Giniego**

Tutaj wyjaśniam jedno z kryteriów podziału drzewa. Indeks Giniego opisuje wymieszanie klas w węźle. P oznacza udział danej klasy. Jeśli wszystkie obserwacje należą do jednej klasy, indeks wynosi zero. Przy równych udziałach dwóch klas wynosi jedną drugą. Dolny wzór oblicza poprawę po podziale, uwzględniając liczebność nowych węzłów. Drzewo może wybierać podział, który daje największą poprawę.

**Slajd 28. Wariancja średniej z ocen drzew**

Ostatni lemat pokazuje znaczenie zależności między ocenami drzew. B to liczba ocen, v ich wspólna wariancja, a ro wspólna korelacja każdej pary. Przy zerowej korelacji wariancja średniej maleje jak jeden przez B. Przy stałej dodatniej korelacji pozostaje składnik v razy ro. Dowód otrzymujemy przez dodanie wariancji i kowariancji oraz podzielenie przez B do kwadratu. W tym uproszczonym modelu korzyść z uśredniania zależy więc również od korelacji ocen.

**Slajd 29. Pytania podsumowujące**

Na zakończenie odpowiem na trzy pytania z tego slajdu.

Pierwsze: dlaczego ostatnia znana etykieta ma indeks t minus jeden? Ponieważ etykieta t opisuje następną sesję. Po sesji 100 znamy już etykietę 99, ale etykietę 100 poznamy dopiero po sesji 101.

Drugie pytanie dotyczy lambdy. Przy tym samym liściu i tych samych sumach pochodnych większa lambda zwiększa mianownik wzoru na wagę. Wartość bezwzględna niezerowej wagi maleje, więc poprawka jest mniejsza.

Trzecie: dlaczego jednakowa trafność może dać różne zwroty? Trafność liczy poprawne prognozy, a kapitał zależy również od wielkości zmian, zajętych pozycji i kosztów. Pokazany przykład z dużym spadkiem ilustruje tę różnicę. Dziękuję za uwagę. Pokażę jeszcze wykorzystane źródła.

**Slajd 30. Bibliografia I**

Tutaj znajduje się pierwsza część bibliografii. Obejmuje źródła dotyczące szeregów czasowych, lasów losowych, XGBoost oraz drzew klasyfikacyjnych. Numery odpowiadają odsyłaczom przy definicjach, twierdzeniach i wzorach.

**Slajd 31. Bibliografia II**

Druga część bibliografii obejmuje źródła dotyczące oceny prognoz, wskaźnika Sharpe’a oraz wskaźników technicznych. Na tych publikacjach i materiałach opierają się przedstawione definicje i metody. To kończy moją prezentację.
