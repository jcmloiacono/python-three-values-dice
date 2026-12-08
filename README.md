# Python Three Values Dice Game

[English](#english) | [Italiano](#italiano)

## English

A small single-player dice simulation in Python. The original exercise was completed following [mclibre.org's Python materials by Bartolomé Sintes Marco](https://www.mclibre.org/consultar/python/), distributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The exact exercise page is not identified. This version separates and updates the earlier code from [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas).

Choose three integers and roll a positive number of six-sided dice. The program counts each die whose value matches at least one choice. More than half matching is a win, exactly half is a draw, and fewer is a loss. As in the original exercise, choices may be repeated or outside the range 1–6; these do not increase the number of matches.

### Run

Python 3 is required; no third-party packages are needed.

```bash
python3 dice_game.py --choices 1 3 6 --dice 8
python3 dice_game.py --choices 1 3 6 --dice 8 --seed 12
```

Using the same optional seed makes the rolls repeatable. The command-line output is in English.

## Italiano

Una piccola simulazione di dadi per un giocatore in Python. L'esercizio originale è stato svolto seguendo i [materiali Python di mclibre.org di Bartolomé Sintes Marco](https://www.mclibre.org/consultar/python/), distribuiti sotto [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). La pagina esatta dell'esercizio non è stata identificata. Questa versione separa e aggiorna il precedente codice di [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas).

Si scelgono tre interi e si lancia un numero positivo di dadi a sei facce. Il programma conta ogni dado che coincide con almeno una scelta. Se coincide più della metà si vince, se coincide esattamente la metà si pareggia, altrimenti si perde. Come nell'esercizio originale, le scelte possono essere ripetute o fuori dall'intervallo 1–6; questo non aumenta il numero di corrispondenze.

### Avvio

È necessario Python 3; non servono pacchetti di terze parti.

```bash
python3 dice_game.py --choices 1 3 6 --dice 8
python3 dice_game.py --choices 1 3 6 --dice 8 --seed 12
```

Usando lo stesso seme facoltativo si ottengono lanci ripetibili. L'output da riga di comando è in inglese.
