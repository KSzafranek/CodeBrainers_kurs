# CodeBrainers_kurs
Własne ćwiczenie bazujące na wiedzy z kursu

To repozytorium zawiera kod napisany podczas w trakcie trwania kursu w CodeBrainers. Znajdują się tu proste ćwiczenia, funkcje oraz testy, które pokazują podstawy języka i pracy z pytestem.

Wymagania: Python 3.10+

pytest (opcjonalnie, do testów)

Instalacja pytest:
<pre>
pip install pytest
</pre>
Testy jednostkowe (pytest)

Repo zawiera również testy, które sprawdzają różne scenariusze działania funkcji:

osoba pełnoletnia z dokumentami - może jechać

osoba niepełnoletnia - nie może

brak prawa jazdy - nie może

brak ubezpieczenia - nie może

przypadek brzegowy: dokładnie 18 lat

Uruchamianie testów:
<pre>
pytest -v
</pre>