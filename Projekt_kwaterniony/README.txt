WIZUALIZACJA OBROTU 3D
====================

OPIS PROJEKTU
-------------
Wizualizacja Obrotu 3D to program przedstawiający obrót sześcianu
w przestrzeni trójwymiarowej z wykorzystaniem kwaternionów. W oknie
programu widoczny jest sześcian, układ osi współrzędnych X, Y i Z
oraz wartości kwaternionu określającego aktualną orientację obiektu.

Program umożliwia ręczne obracanie sześcianu za pomocą klawiatury,
uruchomienie obrotu automatycznego oraz przywrócenie początkowej
orientacji. Można również pokazać lub ukryć informacje o kwaternionie.

ZASADA DZIAŁANIA
----------------
Wierzchołki sześcianu są opisane współrzędnymi (x, y, z). Do określania orientacji obiektu wykorzystywane są kwaterniony, które pozwalają reprezentować obroty w przestrzeni trójwymiarowej i łączyć kolejne obroty za pomocą mnożenia.

Kwaternion ma postać:

    q = a + bi + cj + dk

Do opisania obrotu o kąt alfa wokół osi o jednostkowym wektorze
u = (ux, uy, uz) tworzy się kwaternion:

    q = cos(alfa / 2) + u * sin(alfa / 2)

Wektor przestrzenny (x, y, z) jest reprezentowany jako kwaternion
(0, x, y, z). Aby go obrócić, wykonuje się działanie:

    v' = q * v * q^(-1)

Wynik zawiera nowe współrzędne obróconego wektora. Dla kwaternionu
jednostkowego odwrotność jest równa sprzężeniu. Dlatego przed
wykonaniem obrotu kwaternion jest normalizowany.

W programie kwaternion określa aktualną orientację sześcianu. Po
naciśnięciu klawisza tworzony jest kwaternion opisujący obrót o 3 stopnie
wokół wybranej osi. Następnie jest on mnożony przez kwaternion
dotychczasowej orientacji. W ten sposób kolejne obroty są łączone,
a orientacja obiektu jest aktualizowana. Po aktualizacji kwaternion
jest normalizowany.

W trybie automatycznym program wykonuje kolejne obroty wokół osi Y.
Po obliczeniu nowych współrzędnych wierzchołków program przekształca
je na położenia na ekranie za pomocą projekcji perspektywicznej.
Następnie rysuje krawędzie sześcianu oraz osie współrzędnych.

UKŁAD OSI
---------
Osie współrzędnych są wyświetlane razem z sześcianem i zmieniają
orientację zgodnie z obrotem obiektu:

    X - czerwony
    Y - zielony
    Z - niebieski

STEROWANIE
----------
STEROWANIE
----------
Strzałka w lewo  - obrót wokół osi Y o -3 stopnie
Strzałka w prawo - obrót wokół osi Y o +3 stopnie
Strzałka w górę  - obrót wokół osi X o -3 stopnie
Strzałka w dół   - obrót wokół osi X o +3 stopnie
Q                 - obrót wokół osi Z o -3 stopnie
E                 - obrót wokół osi Z o +3 stopnie
Spacja            - włączenie lub zatrzymanie automatycznego obrotu
                    wokół osi Y
R                 - przywrócenie początkowej orientacji sześcianu
I                 - pokazanie lub ukrycie informacji o kwaternionie
Esc               - zamknięcie programu

WYMAGANIA I URUCHOMIENIE
------------------------
Do uruchomienia programu wymagany jest Python 3 oraz biblioteka Pygame.

Instalacja biblioteki:

    python -m pip install pygame

Uruchomienie programu z katalogu projektu:

    python main.py

STRUKTURA PLIKÓW
----------------
main.py          - uruchamianie programu, obsługa okna i sterowania
quaternion.py    - działania na kwaternionach
vector3.py       - reprezentacja wektorów trójwymiarowych
rotation.py      - tworzenie kwaternionów obrotu i obracanie wektorów
objects.py       - współrzędne wierzchołków i krawędzie sześcianu
renderer.py      - projekcja oraz rysowanie sześcianu i osi
