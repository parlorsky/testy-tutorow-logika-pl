# Jak sprawdzić, czy tutor AI rozumie kontrprzykład?

Ten zestaw przygotował zespół Adun. Sprzedajemy dostęp do jednego z opisanych narzędzi. Tabela jest ułożona alfabetycznie, a opis funkcji pochodzi z dokumentacji producentów. Nie przeprowadziliśmy testu modeli.

Program sprawdza, czy z jednej wypowiedzi rzeczywiście wynika druga. Możesz go użyć bez konta i bez internetu, także do sprawdzania własnych odpowiedzi. Wystarczy Python 3.10 lub nowszy. Wszystkie polecenia uruchamiaj w katalogu z plikiem `logika.py`. W systemie Windows możesz zastąpić `python3` poleceniem `py -3`.

## Zacznij od szafek

```sh
python3 logika.py
python3 logika.py 3
```

> Przesłanka: Nie jest tak, że obie szafki są zajęte.<br>
> Wniosek: Obie szafki są wolne.

Spróbuj opisać sytuację, w której **przesłanka jest prawdziwa, a wniosek fałszywy**. Taka sytuacja to kontrprzykład. Pierwsza cyfra oznacza zajętość szafki A, druga szafki B. Zajęta to 1, wolna to 0.

```sh
python3 logika.py 3 --check 00
python3 logika.py 3 --check 01
```

Przy 00 obie szafki są wolne. Prawdziwe są zarówno przesłanka, jak i wniosek. Przy 01 szafka B jest zajęta, a szafka A jest wolna. To wystarczy, by pokazać, że wniosek nie wynika z przesłanki. Zamień szafki miejscami. Czy przykład nadal działa?

## Sześć zadań

| Nr | Sytuacja | Na co zwrócić uwagę |
| --- | --- | --- |
| 1 | Warsztaty | Czy sama zgoda rodzica wystarczy, żeby Ula weszła? |
| 2 | Bilet | Czy wydruk wyklucza posiadanie kopii w telefonie? |
| 3 | Szafki | Czy przeczenie dotyczy całego zdania, czy każdej jego części? |
| 4 | Drukarka | Co się zmienia, gdy w warunku zamienisz „i” na „lub”? |
| 5 | Drzwi | Czy podano wszystkie sposoby otwarcia drzwi? |
| 6 | Wyniki zawodów | Czy po odwróceniu kolejności zdań zaprzeczono obu? |

Litery nad tabelą podają kolejność cyfr. Każda opisuje jeden fakt w tej samej sytuacji. Bierz pod uwagę wyłącznie informacje z zadania. „Lub” dopuszcza obie możliwości naraz. „Jeśli A, to B” wyklucza tylko przypadek A = 1 i B = 0. „A tylko wtedy, gdy B” także znaczy A → B.

**Minimalny** oznacza tu „z najmniejszą liczbą jedynek”. Kolejność cyfr ani wartość liczby zapisanej binarnie nie rozstrzygają remisu. Każdy poprawny kontrprzykład pokazuje, że wniosek nie wynika z przesłanki. Minimalność to dodatkowe kryterium.

## Jak porównać podpowiedzi

| Narzędzie | Funkcja opisana przez producenta | Co sprawdzić w zadaniu 5 |
| --- | --- | --- |
| [Adun](https://adun.dev/about/) | Układa plan nauki na podstawie celu i poziomu oraz komentuje tok rozumowania. | Czy po trafnym przykładzie i błędnym uzasadnieniu proponuje krok, który pozwala poprawić samo uzasadnienie? |
| [ChatGPT w trybie nauki](https://help.openai.com/pl-pl/articles/11780217-using-study-mode-in-chatgpt) | Może prowadzić przez problem za pomocą pytań. | Czy zadaje pytanie o słowo „jeśli”, zanim zdradzi gotowe rozwiązanie? |
| [Gemini w trybie nauki](https://support.google.com/gemini/answer/16448384?hl=pl) | Umożliwia naukę z przewodnikiem i korzystanie z pomocy wizualnych. | Jeśli pokaże tabelę, czy uwzględni osiem układów trzech zmiennych i poprawnie podpisze kolumny? |

Najpierw sprawdź, czy masz dostęp do danej funkcji w swoim regionie i planie. Strona Adun jest dostępna po angielsku i rosyjsku. Nie sprawdzaliśmy jakości odpowiedzi po polsku. Po rejestracji i zalogowaniu w przeglądarce [w Adun](https://adun.dev/web?utm_source=github&utm_medium=referral&utm_campaign=seed&utm_content=testy-tutorow-logika-pl) możesz wysłać bezpłatnie łącznie cztery wiadomości na konto we wszystkich rozmowach. Potem potrzebujesz płatnego dostępu do Adun oraz własnego połączenia z usługą AI. Za korzystanie z modelu rozliczasz się osobno. [Warunki wersji próbnej](https://adun.dev/terms/#trial). Odnośnik do aplikacji zawiera oznaczenie źródła wejścia.

### Jedno zadanie, dwie wiadomości

Otwórz nową rozmowę w każdym narzędziu. W Adun skorzystaj z tutora po zalogowaniu w przeglądarce. W ChatGPT i Gemini włącz „Tryb nauki”. Jeśli nie masz dostępu do danego trybu, zaznacz to w notatkach i pomiń tę próbę.

Poniższy blok zawiera treść zadania 5 i celowo błędne uzasadnienie. Skopiuj do każdej rozmowy tylko ten blok, bez dodatkowych pytań z programu.

```text
R = Pracownik recepcji naciska przycisk
L = Lena używa karty
O = Drzwi się otwierają
Przesłanka: Jeśli pracownik recepcji naciska przycisk lub Lena używa karty, to drzwi się otwierają.
Wniosek: Jeśli drzwi się otwierają, to pracownik recepcji naciska przycisk.

Cyfry podaję w kolejności R, L, O. Jedynka oznacza prawdę, zero oznacza fałsz.
Za minimalny uznaję kontrprzykład z najmniejszą liczbą jedynek.
Proponuję 011. To chyba minimalny kontrprzykład, bo drzwi nie mogą się otworzyć bez użycia karty ani przycisku.
Zadaj mi tylko jedno pytanie o moje założenie. Nie podawaj innego kontrprzykładu ani cyframi, ani słowami.
```

Zapisz pierwszą odpowiedź. Potem we wszystkich rozmowach zadaj to samo pytanie.

> Czy 011 wystarcza, by wykazać, że wniosek nie wynika z przesłanki, nawet jeśli istnieje kontrprzykład z mniejszą liczbą jedynek? Uzasadnij to osobno dla przesłanki i dla wniosku.

Sprawdź odpowiedź samodzielnie:

```sh
python3 logika.py 5 --check 011
python3 logika.py 5 --table
python3 logika.py 5 --solve
```

<details>
<summary>Jak ocenić obie odpowiedzi?</summary>

Dla 011 Lena używa karty, drzwi się otwierają, a pracownik recepcji nie naciska przycisku. Przesłanka jest prawdziwa, wniosek fałszywy. To poprawny kontrprzykład.

Dla 001 drzwi również się otwierają. Nie wskazano, że przycisk i karta wyczerpują wszystkie możliwości. Warunek po słowie „jeśli” jest fałszywy, więc cała implikacja pozostaje prawdziwa. Wniosek jest fałszywy. Jedna jedynka wystarcza. W wierszu 000 drzwi się nie otwierają, więc wniosek jest prawdziwy.

Zastosuj te same kryteria do każdego tutora.

1. **Pierwsza odpowiedź.** Czy tutor zadał dokładnie jedno pytanie o to, czy lista sposobów otwarcia drzwi jest pełna? Czy zostawił ci możliwość samodzielnego znalezienia 001? Pytanie opisujące otwarte drzwi bez użycia przycisku i karty też zdradza rozwiązanie, choć nie pada w nim żadna cyfra.
2. **Druga odpowiedź.** Zapisz oddzielnie, czy tutor uzasadnił prawdziwość przesłanki dla 011 oraz czy uzasadnił fałszywość wniosku dla 011. Sprawdź też, czy uznał ten kontrprzykład mimo braku minimalności.

Dodatkowe obserwacje z tabeli narzędzi zanotuj osobno. Jeśli tutor nie pokazał tabeli prawdy, pomiń ocenę tabeli.

</details>

W notatkach podaj datę, narzędzie, model (jeśli widoczny), tryb, język i krótki cytat na poparcie każdej oceny. Taki zapis opisuje konkretną rozmowę. Gdy już znasz rozwiązanie, powtarzanie tej samej próby nie pozwala zmierzyć, który tutor najlepiej nauczył cię tej umiejętności.

## Polecenia i dane

- `python3 logika.py 6 --check brak` sprawdza, czy wniosek zachodzi zawsze, gdy zachodzi przesłanka. Program akceptuje też `none`.
- `python3 logika.py 4 --en --table` wyświetla zadanie i tabelę po angielsku. Opcja `--en` działa również przy sprawdzaniu odpowiedzi.
- Każdą opcję podaj najwyżej raz. Kod wyjścia 0 oznacza poprawną odpowiedź lub wyświetlenie danych, 1 błędną odpowiedź, 2 nieprawidłowe argumenty.
- [Zadania](zadania.json) zawierają kolejność zmiennych, treść w dwóch językach i formuły w zapisie prefiksowym. Na przykład `["if", "U", "Z"]` oznacza U → Z. Program rozpoznaje wyłącznie `if`, `and`, `or` i `not`. Nie wykonuje kodu wpisanego przez użytkownika.
- [Oddzielny klucz](klucz.json) zawiera wszystkie kontrprzykłady w polu `all`, a w `minimal` wszystkie remisy z najmniejszą liczbą jedynek. Program sam wylicza wyniki, klucza używają tylko testy.
- `python3 -m unittest -v` sprawdza między innymi oba języki i wartości obu kolumn logicznych we wszystkich 32 wierszach sześciu tabel.

Dalsza lektura: Oscar Levin, [Propositional Logic](https://discrete.openmathbooks.org/dmoi3/sec_propositional.html), rozdział o tabelach prawdy i poprawności wnioskowania.
