## Halda

Lehce změněná implementace max haldy jako binárního stromu.
S trochou znalosti šablon v C++ je možné ji použít jako prioritní frontu.

Stojí za rozmyšlení (a jednoduchou implementaci), že ve funkci `getMax` není třeba volat rekurzivní `heapify`.
Cestu z první pozice dolů je možné implementovat i pomocí cyklu, podobně jako u funkce `insert`.
Princip fungování je zhruba stejný, víme, že rodičovskou dominanci narušuje jen jeden prvek.

## Hornernovo schéma

Ilustrace Hornerova schématu a případných problému s polynomy.
Potřebuje `multiprecision` z Boostu.
Pro vyhodnocení je vybrán obzláště nepříjemný [polynom](https://en.wikipedia.org/wiki/Wilkinson%27s_polynomial) a je pěkně vidět, jak výsledek záleží na použíté přesnosti.
