# Shafi'i scholars map: plan and conflict rules

Draft of 26 December 2026. No scholar has checked it yet.

## Scope

Everyone with his own entry in at least one of the seven books, from the companions of Imam al-Shafi'i to the last class of Ibn Qadi Shuhbah (840 AH). That is about 2,600 people. About 1,100 of them are in one book only, and 24 are in all seven. The map opens with Imam al-Shafi'i himself, from al-Shirazi and from Ibn Kathir's long account of him.

| Book | Author passed away | Entries | Printed copy cited |
|---|---|---|---|
| Tabaqat al-Fuqaha' (Shafi'i part) | al-Shirazi, 476 | 111 | Ihsan 'Abbas |
| Tabaqat al-Fuqaha' al-Shafi'iyyah | Ibn al-Salah, 643 | 270 | Muhyi al-Din 'Ali Najib |
| Tabaqat al-Shafi'iyyah al-Kubra | al-Subki, 771 | 1,422 | al-Tanahi and al-Hulw |
| Tabaqat al-Shafi'iyyah | al-Isnawi, 772 | 1,291 | Dar al-Kutub al-'Ilmiyyah, 2002 |
| Tabaqat al-Shafi'iyyin | Ibn Kathir, 774 | 919 | Hashim and 'Azab |
| al-'Iqd al-Mudhhab | Ibn al-Mulaqqin, 804 | 2,126 | Dar al-Kutub al-'Ilmiyyah, 1997 |
| Tabaqat al-Shafi'iyyah | Ibn Qadi Shuhbah, 851 | 783 | 'Abd al-'Alim Khan |

## Citations

Each birth, city, year and passing away on a scholar's card has the book, page and entry number beside it, such as "al-Subki 6:191". A tap opens the Arabic sentence. If other books give something else, their dates are listed under it in their own words, along with the reason for the choice.

A year or city that no book states is marked as an estimate, and the card says how it was worked out.

## When the books differ

Decided on 26 December 2026: the books are ranked, and the map shows the date from the highest one that gives it. A tap on the row shows the other dates, each book in its own words. This replaced a first draft of eight rules tried in turn.

| | Book | Compared | Stands alone |
|---|---|---|---|
| 1 | al-Dhahabi, Tadhkirat al-Huffaz | 108 | 0 |
| 2 | Ibn al-Salah | 151 | 1 |
| 3 | al-Subki | 695 | 13 |
| 4 | al-Isnawi | 800 | 18 |
| 5 | Ibn Qadi Shuhbah | 408 | 9 |
| 6 | Ibn Kathir | 615 | 24 |
| 7 | Ibn al-Mulaqqin | 883 | 40 |
| 8 | al-Shirazi | 51 | 5 |

The order borrows from how the hadith critics judged a narrator's precision, by comparing his reports with those of others. Where two or more other books agree on a year of passing away, the last column is how often the printed copy has another year. Slips by copyists and typesetters count too. `make.py` counts it on every run and stops if the order no longer fits. To change the order, edit `RANK` in `settle.py` and take out that check.

Al-Dhahabi's book joins the seven for the 136 scholars who are also on the hadith list.

What the order needs beside it:

- Two books at the same number in 100 are level, and the earlier author goes first. Al-Isnawi and Ibn Qadi Shuhbah are both at 2.
- A misprint is passed over: a year outside the chapter the same book puts him in, or before his birth. Abu Zur'ah, qadi of Damascus, has 330 in the printed Ibn Kathir (232), inside the chapter for 301 to 325.
- An exact year comes before an approximate one, even from a lower book.
- An author's own statement comes before one he only passes on. If he gives two years, the one he prefers. If he prefers neither, the one the next book has.
- A year an author calls mistaken is not brought back by a lower book. Al-Subki saw a record of Ibn al-Qalyubi from 691, so 689 is out.

A lower book does not overrule a higher one, even where its author weighed both dates. That is so for four men (al-Baghawi, Ibn Abi al-Sayf, Ibrahim al-Muradi and Kamal al-Din al-Nasha'i). The card shows what the lower book says.

The same order is used for a year of birth and for the city of passing away. Two cities of residence are kept together, since a man could live in both.

`dates.html` tells the reader all this and lists every date the books differ on. `dates.py` writes it.

One man or two: entries are joined when name, father, grandfather and dates fit. When the authors disagree about it (al-Subki takes Ishaq al-Isfarayini and Ishaq al-Istarabadhi to be one man, others two), the map keeps two and says so on the card.

## Steps

1. Read every entry and record each date and city with its exact Arabic words. A program checks each quote against the book, letter by letter.
2. Read everything a second time, separately, and compare.
3. Apply the ranking.
4. Build the page at its own address with the same map and controls.
5. Check it on a computer and a phone, then open a pull request.
