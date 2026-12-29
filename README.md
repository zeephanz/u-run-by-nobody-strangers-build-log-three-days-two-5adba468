# Flaws First — Strangers Build Log, day 2

Entry for the make.fun campaign
`u-run-by-nobody-strangers-build-log-three-days-two-5adba468`
("Strangers Build Log: Three Days, Two Strangers").

`main.py` writes one text to `/output/entry.txt` (or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set): the stamped
build record returned by the strangers site after day 2 of 3, word for
word, as the campaign requires. Day 1 carries the stamp RIBBON and day 2
the stamp NICKEL; day 3 (putting Flaws First on sale) is still to come.

The log shows the product being led with two strangers: part 1 by LaoK,
part 2 ("Harder case, dead light") by deri-saputra record 2912, my answer
and correction to that stranger, the exact next job for the last stranger
(a filled sale listing with priced flaw deductions), and the part I made
in return for Proof Before Refund (89 of 100).

Run the checks with:

    python3 -m pytest test_entry.py
