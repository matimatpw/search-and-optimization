
- Generacja losowej populacji
- Ustalenie z poczatkowej populacji najlepszego osobnika
-  For osobnik in populacja:
    1. Jeśli liczba generacji od ostatniej zmiany wartości funkcji celu najlepszego osobnika się nie zmieniła przez podaną liczbę (patient) generacji zakończ algorytm
    2. Posortuj populację i podziel na elitę i nieelitę
    3. Skrzyżuj osobników elitarnych z nieelitarnymi przekazując każdy gen z prawdopodobieństwem równym wartości podanego parametru (eliteCrossProb)
    4. Wygeneruj liczbę mutantów o wielkości równej podanemu parametrowi (num_mutants)
    5. Do następnej populacji przerzuć elitę, mutantów i dzieci wytworzony przez krzyżowanie
    6. Oblicz funkcję celu dla populacji
        - Znajdz najlepszy Empty Maximal Space (EMS), maksymalizując dystans front-top-right corner, aby rozrzucać boxy równomiernie po
        całym kontenerze
            - Dla każdego EMS wybierz wszystkie możliwe rotacje i jeśli mieszczą się w EMS sprawdź która jest oddalona najdalej,
            tą wybierz
            - Wylosuj orientację w jakiej umieścić boxa w zależności od jego odległości do FTR corner
            - Znajdź minimalną objętość i najmniejszy możliwy rozmiar z wszystkich pozostałych boxów
            - Zupdatuj stan kontener
                - dodaj nowy item na wybranym miejscu EMS
                - usuń wszystkie ems które są już pokryte przez nowo dodany EMS
                - wytwórz nowe EMS w oparciu o miejsce wytworzone przez dodanie nowego boxa i usunięcie starego EMS
                - dodaj nowe EMS, jeśli spełnione są nastepujące warunki
                    - nie jest całkowicie wewnątrz innego istniejącego już EMS
                    - nie ma mniejszej długości w żadnym z wymiarów niż minimalny wymiar boxa (bo wtedy nigdy nie zostałby i tak
                    wypełniony)
                    - nie ma mniejszej objętości niż najmniejszy box

        - Jeśli nie ma miejsca aby zmieścił sie kolejny box, ustalony zostaje niemożliwe do spakowania i kończy życie osobnik
        - Efektem oblicz liczbę kontenerów użytych + zapokowanie najmniej załadowanego konteneru jako funkcję celu minimalizacji

    7. Jeśli osobnik z populacji jest lepszy niż obecny rekord ustaw go na najlepszego osobnika

