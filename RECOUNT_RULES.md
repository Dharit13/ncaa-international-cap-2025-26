# Rules for the recount

Finished on 23 December 2026 at 14:18 New York time, before any new list was counted.

Some lists in the roster file show the 2026-27 team, and for others the season is not confirmed. On 23 December I approved collecting 646 such lists again for 2025-26. They are in the file `to_collect.csv` of the dataset draft (SHA-256 `3adce4ca6b988ca60eb1e399642baafee71bc501d3098af71c81d4b62136fbb4`). Of the 3,615 teams that would have been over the cap on the hometown count, 281 are among them. When a version of the roster file has the new lists, the count will be run again by these rules.

## What was known

- A first version of these rules is from 13:53, and the collection began at 14:00. This version came after three checks of the first one.
- On the morning of 23 December an agent had already opened the 2025-26 page of 364 of these lists (section 11 of `AMENDMENTS.md`). It saved the number of athletes on 361 of the pages and printed new hometown counts for 15 of the lists. By those counts one of the 15 teams would move to over.

## The rules

1. The recount is the first run of `count.py` on the first version of the file that has the new lists and passes its own checks, however many of the 646 it has. The SHA-256 of that version and of `count.py` go into `AMENDMENTS.md` before the run.
2. The counting rules, the reading of hometowns, the seven schools left out and the two estimates stay as they are in `RULES.md` and `AMENDMENTS.md`. The matched count uses the NCAA shares for 2025-26. They are matched on the teams counted, without the seven schools.
3. A list with a confirmed 2025-26 page replaces the old one, even if it is shorter or has fewer hometowns.
4. If no 2025-26 page is found for a list, the old list stays in both estimates and counts as weak, even if it is known to show the 2026-27 team.
5. A list is weak for its season if the file gives any of its athletes a season other than 2025-26. This replaces the test on the link and the flags on 13 basketball lists. The note that Lehman men's tennis mixes men and women goes if the new list has only men. The other reasons for a weak list stay.
6. The new version already has the corrected lists, so `corrected_lists.csv` is not applied to it.
7. Before the run, the hometown texts that `places.py` cannot read are listed without teams or names. They are read by the rules in section 4 of `AMENDMENTS.md`, and a reading holds for every team in the file.
8. If the new version also changes other lists or adds teams, the effect of those changes is given on its own line.
9. The hand check keeps the 30 teams it has. None of them is among the 646 lists, so it does not test the new lists, and the report will say so. If it finds an error, the same error is corrected on every team in the old and the new count, and the effect is given on its own line.
10. Comparisons with the corrected build stay tied to version 2.1.2, because that build has the old lists.
11. The report gives the new estimates with the old ones beside them and the number of teams that moved each way, whatever the difference is. Corrections after the recount will be listed in `AMENDMENTS.md`.
