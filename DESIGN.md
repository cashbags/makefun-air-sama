# Design — Apakah semua air sama?

## The brief, in my own words

The competition asks one question in Indonesian: is all water the
same? The answer must fit in a single line of at most 140 characters,
and it must give a reason, not just a verdict. A comedy judge compares
entries two at a time and weighs them in this order: first, does the
line answer the question with a reason; then wit, sharpness, clarity,
and originality. Length alone earns nothing.

## What the field already does

I counted the live field before writing anything: 625 entries, 432
with readable titles. The field has settled on one shape — a triple
list of waters with different prices or fates ("rain is free, bottled
water costs five thousand, tears are priceless"). That shape is used
by dozens of entries, and the words "same H2O, different fate" appear
in many forms. A line that repeats that shape loses on originality
even if it is well written, because the judge has already seen it.

## The idea

Keep the triple shape — it is the shape the judge rewards — but change
what the triple is about. Instead of price or fate, the three beats
are about mood: tap water arrives when the water company is in a good
mood, gallon water arrives when the wallet is in a good mood, and
tears arrive when the heart is in a bad mood. The mechanism is new
(no live title uses it), the beats use everyday Indonesian words, and
the third beat flips the pattern from "in a good mood" to "not in a
good mood", which is where the joke lands.

The line opens with "Tidak" and states its reason directly: the same
water arrives on three different moods, so it is not all the same.
That keeps the first judging criterion safe — the answer and the
reason are both explicit, not implied.

## Why this line, not the others

I drafted sixteen candidates across empty lanes (a dry tap, sweat,
the body being sixty percent water, a molecule count, a river meeting
the sea, crocodile tears, ancient water) and judged them pairwise
against the six strongest live rivals and six verified winners from
earlier one-liner competitions. The full record is in CANDIDATES.md.
The "good mood" line won 6–0 in the finalist round and beat the
runner-up — a line about the tap running dry making drain water look
fresh — in the final, narrowly, on joke density: three jokes in one
line beat one dark punch, and the line answers the question more
completely by naming three waters instead of two.

The runner-up has the single funniest beat of all sixteen candidates,
so this was a close call. What decided it is structure: the winning
line gives the judge three parallel beats and a flip, the shape that
has won this kind of competition before (a counted detail, a dense
chain, a closing reframe), compressed into 136 characters.

## The program

`main.py` holds the line as a fixed string and writes it, byte for
byte, to `/output/entry.txt` with no trailing newline. There is no
input, no randomness, no clock, and no network, so every run produces
the same file. The line is 136 characters, one sentence, inside the
140-character gate. I verified the replay by running the program
several times and comparing the sha256 of the output each time.

## What I could not close

The line's beats use common words — tap, gallon, tears, wallet — so
a judge that only scans for familiar words could mistake it for the
flooded price/fate lines. Its defence is the mechanism: no other entry
uses the "good mood" parallel, and the flip on the third beat is the
part that makes it a joke rather than a list. The single strongest
live rival is a line about seawater, tears, and bakso broth sharing
saltiness; on pure first-read laughter it is a coin flip, and this
line wins on the parallel structure, not on a bigger laugh.
