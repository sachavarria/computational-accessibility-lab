# Reading the plates

The four source tables in [tables.txt](tables.txt) are in presentation order within each trial. Each header gives the grouped and temporal trial numbers, then requested group, digits, time and ID. Each subsequent line lists group, row letter, time, ID and digits. [cells.csv](cells.csv) records every visible row association by letter, with an empty string for no rows. The reply is the final answer. Expected is obtained by applying both requested tests. The original phone screenshots remain private.

Before collection we predicted greater preservation of requested fields, lower preservation of unnecessary fields, high answer accuracy and occasional complete copying. The row-level scoring and selection of the opening pair were retrospective.

Count an exact field value explicitly linked to a named row anywhere in the displayed account once per row and field. Exclude standalone question echoes, final letters and chat titles. Count C’s ending in 03 from the closing comparison, Y on D in 05 without brackets, and the introductory X on B in 08 even though the list omits it. Count leading zeroes as part of the value. The plates show the union of mentions in original table order. They do not depict the sequence of mentions. A missing display would be unscorable. All eight displays were visible.

For sensitivity, counting only whether a field appears at least once per trial gives 4/4 for all four fields under group + digits except time and ID (3/4 each). Under time + ID, all four fields occur in 4/4 except group (3/4). On that measure digits tie. No inferential tests. Field values can be correlated, the wording differs between requests and the observer may reproduce an entire line together.

Run `python3 plates.py` in this directory to verify the matches and regenerate the figures. The online journal uses the same grids as these static files.

![Two readings](two.svg)

![All pairs](atlas.svg)
