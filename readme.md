# BrainFuck Interpreter

## Opis projektu
Projekt powstał, aby umożliwić łatwiejsze programowanie w ezoterycznym języku programowania, jakim jest BrainFuck. Program umożliwia nie tylko wykonywanie programów w tym języku, ale też debugowanie ich, poprzez ustalenie nowych symboli zwracających obecny stan tablicy programu. 
Zdaję sobie sprawę, że BF jest o wiele bliższy kodowi maszynowemu niż Python. Jednak język ten nie ma praktycznych zastosowań, dlatego wydajność nie była priorytetem przy tworzeniu interpretera. Słowem, może i nie jest zbyt wydajny, ale nie jest też potrzebny.

Projekt powstał w roku 2023, jako zaliczenie przedmiotu *Podstawy Programowania* w Technikum Łączności Im. Janusza Groszkowskiego. 

## O BrainFuck
Jest to ezoteryczny język programowania, którego celem było zminimalizowanie liczby komend, jakie obsługuje język. Program opiera się na tablicy, po której może poruszać się program, korzystając z symboli ">" oraz "<". Może też zmienić wartość komórki, w której się znajduje, o jeden używając symboli "+" i "-". Umożliwia też tworzenie pętli otwieranej poprzez "[" i zamykanej przez "]", pętla powtarza się, do momentu, gdy znacznik będzie na komórce z zerem na jej końcu. Ostatnimi symbolami są "." i "," umożliwiające odpowiednio wypisanie i wczytanie wartości.  Każdy symbol wyświetla lub pobiera jeden znak jako kod ASCII. Wszystkie pozostałe symbole traktowane są jako komentarz.

Przykładowo program wyświetlający "Hello World" wygląda następująco:
```cmd
++++++++++[>+++++++>++++++++++>+++>+<<<<-]>++.>+.+++++++..+++.>++.<<+++++++++++++++.>.+++.------.--------.>+.>.
```
Więcej można przeczytać na Wikipedii pod [linkiem](https://pl.wikipedia.org/wiki/Brainfuck) 
## Wymagania
Do uruchomienia aplikacji potrzebujesz: 
- Python 3.10+


## Struktura projektu
- BrainFuck.py: inicjalizacja programu, pełni funkcje pliku głównego
- cmd_arg.py: ekstrakcja danych z polecenia cmd
- create_shortcut.py: tworzenie "skrótu" do interpretacji konkretnego pliku .bf (tworzy plik .cmd wywołujący interpreter)
- interpreter.py: kod interpretera
- setting.py: obsługa zapisu i konfiguracji ustawień aplikacji z poziomu konsoli  

## Główne funkcje
Program zawiera w sobie opis swoich funkcjonalności, możliwy do przejrzenia po użyciu argumentu --help/-h
### Interpretowanie plików napisanych w języku BrainFuck
Program
naturalnie umożliwia interpretację plików BF wskazanych w argumencie --path lub podanych jako argument nienazwany (po spacji). 
```cmd
BrainFuck.py --path moj_plik.bf
```
```cmd
BrainFuck.py moj_plik.bf
```
Możliwe jest też włączenie trybu debugowania, dodając do polecenia argument --debugger lub -d. W trybie debugowania interpreter obsługuje parę dodatkowych funkcji wykraczających poza zwykłe możliwości języka. Do każdej funkcji można przypisać w ustawieniach wybrany przez użytkownika symbol.
### Funkcje deweloperskie:

| Funkcja           | Działanie                                            |
| ----------------- | ---------------------------------------------------- |
| Znak przerwy      | Wypisuje w konsoli `###`                             |
| Znak podglądu     | Wyświetla stan pamięci i pozycję kursora             |
| Komentarz blokowy | Ignoruje wszystkie znaki aż do kolejnego wystąpienia |

Mechaniki te nie mają zmieniać działania programu, a ułatwić jego debugowanie i rozwój.
### Tworzenie skrótu do konkretnego pliku BF
Program pozwala stworzyć skrót do konkretnego pliku BF jako plik .cmd. Aby taki plik stworzyć, wystarczy dodać tag -c lub -create_shortcut do polecenia.
```cmd
BrainFuck.py moj_plik.bf -c
```
## Przyszłe plany na rozwój
- napisanie wersji w wydajniejszym języku programowania (C# / C++ / asembler)
- stworzenie IDE dla BrainFucka

