# Documentation reading tests, 2026-12-31

The studio's standard asks two reading tests before a project goes public, after a page is rewritten or split, and
once a year. Each is run by a reader that is given the named pages and nothing else: no repository to search, no other
project, no memory of an earlier version. This is the result of both, and of the second run of the first once its gaps
were closed.

## What the two tests ask

- **Test 1, the front page.** `README.md` alone, and nine questions. It passes when questions 1 to 8 are answered
  correctly: what it is, who it is for and when not to use it, whether it works, what is needed first, the first
  command and what a successful run shows, where to look when that command fails, how to report a bug and a flaw, and
  whether the text may be used in a product that is sold.
- **Test 2, the working reader.** `README.md` and `AGENTS.md`, and four jobs: change one named behavior, run the
  checks and say what a passing run looks like, explain one rule and say how to find whether the system meets it, and
  recover from one failure. It passes when each job is answered with a page that exists.

There is no `docs/README.md` here. The front page's own table is this repository's map, it reaches every page, and
`check_standards.py` reports no unreached page. This record is the first file under `docs/`, which the standard names
as the home of a dated reading test.

## Test 1, first run: five of eight

Answered correctly: what the project is, who it is for, whether it works, what is needed before starting, and how to
report a bug or a flaw.

Not answered, with the words that stopped short:

- **The first command.** The page gave a table of documents where a reader expected a command, and no line said that
  nothing can be installed yet.
- **Where to look when the first command fails.** Nothing on the page named a failure at all.
- **Whether a system built from this text may be sold.** The page named the two licenses and pointed at
  `LICENSING.md`, whose second paragraph answers the question in one sentence, but the page never said it itself.

The reader also named the three hardest places, which no fix here addresses: the list of rule states under "How to
read it", the paragraph under "What has been run" that separates a proven mechanism from a proven edition, and the
section on age and identity checks, which turns on a law most readers have not met.

## Test 2: four of four, with two gaps

Every job was answered from the pages named, each with the page and the step. Two gaps in the words:

- The specification's own front matter said an error goes "to the editor", and named no route to one. A reader holding
  a false statement had nowhere to send it.
- The front page's row for `rule_gate.tsv` said what the file holds and never said what its two scopes mean, so the
  difference between a rule the release waits for and one it can wait past was in the file and not on the page.

## What was changed, and where

Committed as `3bb7218`.

- `README.md` gains a **Start** section: nothing can be installed, the one command that does run here, what it needs,
  what it prints, and where a failure is explained.
- `README.md` gains a **License** section that states the sell-and-license sentence `LICENSING.md` already carried.
- `README.md`: the row for `rule_gate.tsv` says what `gate` and `deferred` mean.
- `saxum_system_reference_v0.14.md`: the front matter sends an error to an issue and names the page that says what one
  needs.

## Test 1, second run: eight of eight

A different reader, which had not seen the page before the change, answered all eight correctly and cited the line that
answered each. Its answers to the three new questions were the ones the sections were written to give: the command and
what it writes, `scripts/README.md` as the place a failure is explained, and the license sentence in the words
`LICENSING.md` uses.

## What these tests do not cover

- **The four trials of the published page.** A keyboard alone, a screen reader, a telephone, and paper. They are stage
  4 of [ROADMAP.md](../../ROADMAP.md), and none has been run by a person. Since this record was written, the parts of
  them a program can see are checked: the skip link is the first thing in the body and shows itself on focus, every
  drawing and code block scrolls in a container of its own, the book's page numbers and contents are read back after
  it is written, its tagging is read back too, and the stylesheet may not fit a width to a desktop. What remains is
  what only a person meets: whether the reading order makes sense, whether a table's headers are read with the cells
  of a row, whether the type is comfortable at the width of a hand, and whether it prints well.
- **Whether a page is true.** A reader is given files and asked whether they answer, not whether their claims hold.
  `rule_register.tsv` and the checks in `scripts/` are what judge a claim.
- **A page that is stale.** The reader cannot see an earlier version, so a page that was right in 0.13 and is wrong now
  reads exactly like one that is right.
- **Question 8 of Test 1 asks a reader where the answer is** and not whether the license text supports it. The
  sentence was copied from `LICENSING.md`, which is the summary of the two licenses and says so.

## The printed book

Stage 4 of the roadmap states that the printed pages carry their running heads, their page numbers, and a contents
list with a page number for each part. A program could settle that, and nothing did, so it was measured on the book
this tree builds, 279 pages, and the measurement is now part of `scripts/publish.py`: `--pdf` reads back what it
wrote and reports a page with no number, a page numbered out of its place, a blank page, a contents line that names
a page the book does not have, and a contents line whose page does not open with that part's heading.

On the book as built, every page after the cover carries its own number, each number is the page's place, the
contents lists 245 parts, which is what the publisher counts, and all 207 entries a reader can take from a single
line begin a heading on the page they name. Broken on purpose, on that same book: a page stripped of its number, a
page emptied, and each of the 207 contents lines moved one page on. Every plant was reported.

The test is a heading and not a mention. A page of prose about a subject holds the words of its heading, so the
first version of the check read the page after a part's start as a page that carries it, and passed three of four
one-page moves. It now asks for a line that begins with the part's number and the first words of its title, with the
running head dropped because that head repeats the section's title on every page of the section.

What this does not settle: whether the running heads say the right thing to a reader, whether the type is
comfortable on paper, and whether the page size is the one somebody prints. Those are trials a person runs, and none
has been.

## What the book says about itself

The program's own description promises the book "adds a title page, page numbers, and tags for a screen reader." The
first two are visible to anyone who opens it. The third is not, so it was the part nothing had ever checked, and a
reader of the Markdown never meets it at all.

Measured on the book this tree builds: a title, 279 pages, tag `yes`, a catalog declaring the language `en` and
asking a window to show that title rather than the file name, and 586 headings marked as headings in the structure a
reader moves by. All of it is right.

It is checked now. `scripts/publish.py` reads those five things back after writing the file and reports a book with
no title, no tag, no declared language, no request to display its title, or no heading marked as one. Each was broken
on purpose against the real book and each was reported.

The parts of accessibility that no program can settle stay where the roadmap puts them: whether the reading order
makes sense, whether a table's headers are read with the cells of a row, and whether the four trials of the published
page have been run by a person.

## The release

0.14 has no release. The page and the book are built, and building them is the check this record describes: the program
writes both from the text, reads the book back, and reports a page without a number, a contents line leading to the
wrong page, or a book announcing neither its title nor its language.

Publishing them is the maintainer’s act, and it is blocked rather than undone: this repository refuses a new tag until
the rule that prevents one is lifted, so a release cannot be created from here at all. The built pair sits in `build/`,
which Git ignores, and reproduces byte for byte from the commit it was built at with one command.

The lesson is the one this record exists for. Two sentences claiming the release had been made were written and
committed before it was tried, and the try failed; they were corrected in the next commit rather than left to read as
done.

## Erratum

The paragraph above that begins "There is no `docs/README.md` here" was true when these tests ran, and
it is left as it was written, by the rule that a record is not edited afterward. [`docs/README.md`](../README.md)
was added in `99ed95b`:
it lists every page by the question it answers, and the front page now sends a reader to it rather than to its own
table.

## The mechanical audit that followed

The two reading tests ask whether a stranger can follow the pages. This pass asked a different question: whether
every claim on them survives a program. It ran over all 46 tracked Markdown pages, and over the specification
itself, in one afternoon after the tests.

What held as it stood, needing no correction, with the rule each number was counted by and the commit it was counted at.
Every relative link resolves: 148 by path and 3 within a page, out of 625 inline links, every link on a line outside a
fenced block counted, and several lines carry two or three of them; the 474 absolute targets were not fetched. Every one
of the 2,430 rule citations and the 691 section citations on the review pages names a rule the register has and a
section the specification has, read from the bracketed numbers and the section marks. All 1,000 lines of the reviews
that print a rule with its state match the register, the number and the state read from each line and compared with the
state column. No page skips a heading level, a skip being a jump of more than one level between consecutive headings;
several top-level headings on one page are normal, because each review page holds chapters. Of the 18 fixed lists of
names that [SECTIONS.md](../../SECTIONS.md) locates by section, 16 hold the section's own wording and 2 give the same
thing in other words: the two routes by which a service says it is ready, and the dispositions of a part of systemd,
which the section also divides further. Every em dash and en dash in the repository sits inside a fenced block, and
those blocks hold the proposals' own chapters; none is in prose of ours. A fence was counted as ending only on a line
with nothing after its marks, since several open with a mark that names its language. The count in
[ROADMAP.md](../../ROADMAP.md) that can be recomputed from the page, and the contrast ratio beside it, are checked by
the two programs rather than believed.

Those numbers are counted at `dceb0ee` and move as pages and rules change: the citation count rose by two when a rule
this record's third round reworded began quoting the two rules beside it, and the link count rose as pages gained links.
A reader recomputing one should count at that commit, and treat a difference since then as a page that moved rather than
as a fault.

What did not hold, with the commit that fixed each.

- 29 lines in three reference pages ended mid sentence and carried on below, in 26 paragraphs. Joined and
  rewrapped, and the word list compared before and after on each page: identical. `aa0e188`. 367 lines of the reference
  pages outside their tables still pass 120 columns, 365 of them in no-age-checks.md, and each holds a link,
  which the width rule exempts; 22 short lines remain because the link that follows cannot fit beside them.
- One line of the specification's front matter, which says where to report an error, was 81 columns against the
  79 the text keeps to. `a751dc2`.
- A cold read of the review front page, given that page alone, could not tell what its four number columns
  counted, and read "the name of the file" in step 3 as possibly the front page itself. Both sentences now name
  the part and the file. `05b1750`, with the generator that writes them at `98357fd`.
- The workshop's own checker could not complete its selftest. An arm required the literal "unrecognised" above
  every sibling script's dispatch, and publish.py has always said "unrecognized". Measured on a copy holding
  docform.py as it stood before the spelling was changed, it failed then too, so the defect predates that
  change. The arm now accepts either spelling and names the file it rejects. `9a356ff`.
- The same checker read the governed pages relative to the working directory, so run by absolute path from
  beside the repository it swept the wrong tree and stopped on its own population floor. It resolves against
  the script now, and prints the same 230 lines from either directory. The floor still refuses a short sweep.
  `9a356ff`.
- A third read of this section, applying each stated rule literally, found one citation on the review pages that
  named no rule. `reviews/games.md` cited `[18.4]`, which is a section number in the marks of a
  rule, and the register has 18.4-2 to 18.4-6 and no 18.4. The sentence paraphrases that section's own statement
  that Flatpak is not built, so it cites the section now. Corrected where it is written, a proposal, at `d046a13`,
  and the page regenerated in this commit. The check that reported every citation resolving looked only for
  rule-shaped citations, so the wrong shape was invisible to it; it now counts both kinds, 2,430 rules and 691
  sections, none unresolved.

Vale reports no errors over the 28 pages outside the generated reviews, and five warnings: each is inside a
quotation, from the Indian draft guidelines, the Irish regulator, a news report, a release title, and the Nix
manual, so each stays as quoted.

The page and the book were rebuilt after the one text edit and hash to the same
pair as before it, `b46035e1` and `191c8273` by sha256, which is what a line
break moving and no word changing looks like.
That pair belongs to that edit and not to the book now. The text has changed
again in the third round below, and the pair is `ee3a3311` and `aa4902a3`.

Neither reading test above can settle this pass, and it cannot settle them: a program reads citations, widths,
links and counts, and no program has yet said whether a page states a true thing well.

## The second round, which read the reference pages

The first round checked pages against programs. This one gave the reference folder and four pages around it to
readers who had not seen the project, asked to use them as evidence rather than to check their markup. What they
found was not formatting. It was claims a competent engineer could rely on and be wrong, because the measurement
behind the number was not beside it.

What held. Every measured page opens with SOURCE, MEASURED and SCOPE, and several state what they did not look at.
The rule and gate counts in [ROADMAP.md](../../ROADMAP.md) reproduce from the two lists, and so does the contrast
ratio. The four figures named in [figures/README.md](../../figures/README.md) exist and match the sections that
publish.py draws them for. The route in SECURITY.md agrees with [CONTRIBUTING.md](../../CONTRIBUTING.md), and no page
carries an em dash, an en dash or a buzzword that a grep finds.

What was wrong, and the commit that carries each fix.

- LICENSING.md and the README summarized the text as CC BY-SA 4.0 alone. CONTRIBUTING.md offers text and figures
  under CC BY-SA 4.0 and under MPL-2.0, and gives the reason: so a sentence of a contributor's can move into the
  programs. The page a reader consults to decide whether they may sell a product therefore answered a narrower
  question than the repository does. Both now name both, say either may be taken, and say that a changed text stays
  under the one it was taken under. 19f3b78.
- The measurement page for the two desktops promised that its methods were named in each part, and named none.
  Worse, its two process rows were the source figures in KiB relabelled MB, which is neither MiB nor MB: 196,980
  KiB appeared as 197 MB. They are now 192 and 140 MiB, in the unit the whole-system rows use, and the instruments
  are named: the guest's own /proc/meminfo, RSS from ps, utime and stime from /proc/<pid>/stat over 60 seconds, and
  spicy-screenshot at half-second steps. A compositor zero now says its pid was alive and the same count came back
  twice, so a reader can tell a measurement of no work from a reading that failed. 0656461.
- The NVIDIA page gave four game figures as the new driver's performance without saying whose measurement they are;
  its own source line says nothing was measured here and the numbers are the projects'. The sentence names
  nvdriver-windows. 0656461.
- The device managers page stated 119 commits with no word about how they were counted, and the comparison table
  said no system built from Finix had been found to fail at starting, with nothing to say what was searched. Each
  now names its material: git log at the revision in the source line, and the source and documents that page records
  reading. 0656461 and 9072360.
- The survey listed five distributions as running KDE Plasma without systemd, though its source line records that
  three were run and two come from notes. The sentence now says which three. 9072360.
- One page drew a conclusion from three cases: that both smallest models solve their makers' easy example, 3 of 3,
  "so the test is sound". Three cases of a maker's choosing show that a question reaches a model and comes back
  answered. They say nothing about whether the questions this page asks are sound. 737f544.
- A spelling pass fixed one "behavioral" and left its sibling in the same page, four hundred lines later. 737f544.
- Thirteen paragraphs of ROADMAP.md opened with a bolded fragment and a lowercase continuation. The term is a run-in
  heading with a colon and a whole sentence after it. 7e239ab.
- The width rule in CONTRIBUTING.md exempted a line holding a link and not a table row, so 342 rows of the
  specification's own tables and 71 of the reference pages broke a rule the pages had always broken. The rule now
  says what the pages do. 6e766c2.
- The desktops page named its instruments in four of its six parts, and its
  source line said every part. The part on the icon theme names none, so the
  line now says which parts measure and that this part records what the theme
  packages and GTK do. 94da725.

What was found and left, with the reason. A reader has to be able to tell a judgment from an oversight.

- The NVIDIA page gives 225 against 113 TFLOPS for one card, attributed to an owner named two sentences earlier
  with the issue number beside that name. The link is there, if a reader follows the paragraph rather than the
  number.
- Two pages give a count without the command that produced it, though both carry the date, the revision or the
  branch, and both say the figure is a lower bound. Naming a command that was not recorded would be a worse fault
  than the omission.
- figures/README.md tells a reader that whoever changes a section looks at its figure, and offers nothing to run.
  The figures are drawn from figures/*.dot at every build, so what can drift is the drawing against the section it
  illustrates, which no program reads. That gap stands.
- Four of the eight pages a reader would cite as evidence carry numbers that cannot be reproduced from the page
  alone. They are marked as measurements and are honest about their scope; the gap is the method, and it is recorded
  here rather than closed.

Neither round can settle whether a page states a true thing well. Both can settle whether it states something a
program can check, and whether the number it prints came from where it says.

## The third round, which read the specification's own prose

The first two rounds read the pages around the specification. This one read the
specification: the front matter and section 0, sections 9.1 to 9.3, 18.4, 22.6
to 22.7 and 27.4, and Appendix C, each given to a reader who was asked to
implement it from the section and nothing else. The mechanical rules ran over
the whole document.

What held. All 1,260 rules use one of the three strength words the front matter
allows and no other. Every one of the 80 section references in the sampled
sections names a heading that exists. No table row has a field count different
from its header's. Vale reports no error over the sampled text, and no line
outside a table and a link passes 79 columns. No buzzword from the list in
CONTRIBUTING.md appears, no "not just this but that" construction, and no
signposting opener. Bolded text in the sample is a defined term or a label,
never emphasis on a sentence.

What was wrong, and the commit that carries each fix. In each case the text
left the reader to supply the part that decides how the rule is met, so two
implementers could both comply and disagree.

- `[0.7-23]` said that a service declaring no execution policy gets the system
  default, "never an inherited value", without saying what it would otherwise
  be inherited from. The supervisor, the parent service, the generation and the
  machine are all readings a programmer could take, and one of them would
  forbid a default that a parent sets, which the rest of section 0.7 allows. It
  now says another service. `d113033`.
- `[9.3-12]` let a sealed assistant keep "what the person tells it to
  remember", which the rule does not separate from text on the screen, the same
  text it forbids the assistant to obey. It now says the note is kept through
  an action of the desktop's own, which is the distinction the sentence after
  it already relies on when it makes the desktop ask. `d113033`.
- `[27.4-24]` counted a record when one copy of it "is valid" and named no test
  of validity, while `[27.4-16]` and `[27.4-17]` beside it give the two facts a
  reader can check. It now names them: the length that the copy's own first
  field states, and a version the reader knows. `d113033`.
- Two status labels put a section in the bracket where the document's format
  puts a rule. Neither was the violation it looks like, because the checker
  allows a section that has rules behind it, and in neither was the bracket the
  difficulty. "Not met (§17)" stood beside a paragraph that did name `[17-1]`
  and `[17-2]`, for the text installer; the medium that was never built now
  sits in that paragraph, where a reader meets both failures at once. "Not met
  (§17.9)" described a design decision and not a failure, so it is a plain
  sentence. Removing the two moves the book's count of unmet paragraphs from
  205 to 203. `d113033`.

What was found and left, with the reason. A reader has to be able to tell a
judgment from an oversight.

- The one rule named in the sampled text that the register does not have is
  `[6.3-6]`. Appendix D retires it, and a retired rule is named in the text
  that retires it and is deliberately absent from the list of 1,260. Nothing is
  missing.
- `[22.7-13]` requires a game to have been started and a round played, on a new
  account, on a machine with no network, in the session the edition starts by
  itself, and leaves to the tester who makes the account and what counts as a
  round. Left as it stands: the rule fixes the machine state, the act and the
  record, which is that the page names the release on which it was done, the
  same shape every other rule in section 22.7 uses for a trial. Defining a
  round of a game in a rule about what a page must say would put the makers'
  own definition in the wrong place, and would bind a procedure rather than a
  result.

The text changed, so the book was built again: 245 headings, 398 index entries,
203 unmet and 10 undecided, hashed `ee3a3311` as HTML and `aa4902a3` as PDF.
The review pages that quote a rule were regenerated from the register, and the
only lines that moved in them are the three rules this round reworded.

This round can settle whether a rule is checkable by somebody who has the
section and not the rest of the document. It cannot settle whether the rule is
right, which is the editor's judgment, and it did not reach sections 1 to 8, 10
to 17, 19 to 21, 23 to 26, 28 or Appendices A, B, D and E.

## What was still open when the three rounds ended

Each round left findings it judged rather than fixed. Those were read again afterwards, and three of them turned out to
be fixable from material already on disk.

- The NVIDIA page said that the driver should not be on by default "while its own documents say that it can freeze the
  computer", with no words to search for and no way to tell a report from an inference. The document was read at the
  revision the page records and the warning is there, in a block under "Build nvdriver for your GPU": "a failed bring-up
  can hang the machine or leave the GPU unusable until a power cycle." It is quoted and placed now. `aa953a2`.
- The same page gave 225 against 113 TFLOPS attributed to "the same owner" and an issue named two sentences before,
  which the earlier round counted as a link a reader could follow. It follows without following anything now: the
  sentence names the issue. `aa953a2`.
- figures/README.md told a reader that whoever changes a section looks at its figure and offered nothing to run, so the
  earlier round recorded the gap as standing. It says now what publish.py does check, that there are four figures, that
  each draws, and that the section named for each exists, and what no program reads: whether a drawing still describes
  its section, which cannot drift from the SVG because the SVG is made from the `.dot` at every build. `aa953a2`.
- A reader of the reference folder said that the count "eleven of these pages carry a reading" counts a page whose
  measured line says that nothing was run. The sentence after it already says so: "where MEASURED says that nothing was
  run, the page records what was read, and says so." Nothing changed, and this is written down so that the same reading
  is not raised a third time.

What is left is left on purpose, and a reader should know which.

- ROADMAP.md states how many paragraphs of the implementation were read against the tree, and how many rows of a patch
  list stand for how many files. Both are records of a reading of a tree that is not this repository, so neither is a
  number a program here can recompute. A figure that cannot be re-derived should still be quotable, and the page says
  what was read.
- Three reference pages give a count with the date, the revision or the branch beside it but not the command that
  produced it, and say themselves that the figure is a lower bound. Naming a command that was not recorded would be a
  worse fault than its absence.
- Four of the eight pages a reader would cite as evidence carry numbers that cannot be reproduced from the page alone.
  Each is marked as a measurement and is honest about its scope. Closing that needs the apparatus recorded at the time
  of the measurement, which cannot be recovered afterwards.

## The cold read of two of the review pages

A reviewer read `reviews/text-console.md` and `reviews/secure-boot.md` without the sources they were written
from, the way a reader meets them, and returned FIX-FIRST. Both pages carry the shared review text, so a correction
to it reaches all fifteen, and that is why the fixes are in one place.

- The doubts column stated three things as fact where each rested on a reading of somebody else's repository. The shares
  are counted now: 669 of the 671 commits in a clone of SixOS at the revision used here are under one name, 609 as Adam
  Joseph and 60 as Adam M. Joseph, read on 2027-01-01; 4,629 of the 5,163 commits in the Limine contributors list are
  one person's, read on 2026-12-31. The revision the column names, `26c564b4` of 2026-10-28, is the one that
  `reference/service-managers-compared.md` records, and the column says so now.
- The XLibre line gave Artix's reason as a quotation with no address behind it anywhere on disk. It says now that the
  address is not recorded, and it names what is: one machine's package log, which took neither 25.0.0.24 nor the first
  25.1 while it was updated often until 20 July, then 25.0.0.25 on 4 August and 25.1.9 on 18 August. What nobody has
  shown is still said to be unshown.
- A reviewer could not tell the column's judgment from its evidence, and two of its lines are judgment: that a desktop
  is years of work for one person, and that Microsoft's key is too much for a project of one person. The column says
  which of its lines carry a source and which are the editor's, the Microsoft line says "in my judgment", and the
  review it asked for is the test of the rest.
- The sentence on the states named two of the four. `met` and `checked in part` stood undefined on pages that print
  both beside rules, so a reader could not tell a rule that a check had passed from one that nobody had settled. All
  four are defined now, and the sentence points at `rule_register.tsv`, which names the check and the result for each.
- The reviewer read the em dash at `reviews/secure-boot.md`:546 as a fault. It is inside the fence that quotes the
  submitter's own file, and the 195-column line beside it is in the same fence. Editing a quotation to obey a rule
  about our prose would make the page say that its source wrote something it did not, so both stay.
- The words that the "what does not help" row holds up as filler tripped the style check as prose, twice in each of the
  fifteen pages. They are code spans now, cited rather than written. `vale` reports one warning across the folder, on a
  game whose makers spell its name the British way, which is their spelling and not ours.

The corrections are `292fd5c` in the tree that holds the shared text and `a1fc567` for the pages written from it. The
guard that reads a commit message before it leaves this repository refused the first attempt, because the message named
the folder the pages are generated in; the message says what was regenerated instead.

## Two more cold reads, and the table that a page cannot show

Two reviewers read four more of the review pages without the sources, the way a reader meets them, and both returned
FIX-FIRST. Three of the findings were about the shared text and so reached all fifteen pages; the rest were about one
page each.

- The bootloader row gave a count of commits with the day it was read, which says when but not where. It gives the
  address of the forge's contributor list and says that the list names 82 people, so the share can be recounted.
- The X11 row quoted Artix's reason for going back to X.Org and said that the address of that announcement was not
  recorded. It is recorded now, at `https://artixlinux.org/news.php`, read on 2026-12-31, which gives the reason as "due
  to the unusually high amount of XLibre-related bug reports on our forum" and dates the switch to the 2026.08 ISO. The
  same sentence was corrected in the project's own record of its decisions, and the package log that the timeline comes
  from is named by its path, `/var/log/pacman.log`, so that a reader knows whose machine it is.
- The storage page pointed at step P14 of the HAMMER2 port's roadmap for "a snapshot that can be proved genuine".
  P14 is logical encryption; the step it meant is P24, "snapshots an operator can rely on". The page names that step.
- The build page gave two sizes, 10.7 MB and 5.5 MB, for the lists that nixpkgs publishes with each channel version,
  with no measuring party and no day. Neither can be measured here: the channel is not fetched from a machine this
  repository owns, and a size that nobody present measured would be a number with a source invented for it. The sizes
  are gone and the fact they illustrated stays, that each channel version carries such a list.
- One finding did not hold. The reviewer said that the local-model measurement in the local-ai page gives "18 of 18"
  in the decided facts and puts the caveat, that the narrow questions were written after the first answers were known,
  in the editor's doubts. The caveat is in the facts bullet itself, in the proposal source and in the page, and has
  been there since the proposals were added. Nothing changed.

The reviewers' own reading of the tree found two rows that the rendered page loses a cell from, which no check in the
repository could see: the row for Google's 2026 settlement on the age page carried four fields where its table
declares three, and the last row of the 3.13 table in the CMMC inventory had no closing pipe at all. Both are fixed
and the inventory page is regenerated.

`scripts/docform.py` reads every table row in every markdown file against the header of its table now, outside fences
and outside the build output, with a selftest that places a good table, an overflowing row, a short row, a quoted
table and a row with no delimiter under it, and a fault injected into a copy of the whole tree, which reports six rows
in the age page and leaves the exit code red.

The corrections are `152f4b0` in the tree that holds the proposals and the decisions, `007e7e0` and `65753a0` for the
two rows, `e46528b` for the table check, and `2e9f58a` for the pages written again from the corrected sources.

## Three cold reads, and two checks the reading made necessary

Three reviewers read the last nine review pages without the sources they were written from, the way a reader
meets them. All three returned FIX-FIRST, and every finding was in the subject-specific parts; the shared sections
had been revised the same day and were not re-litigated.

- The games page asked for ten entries of a set it never counted. `games.tsv` holds 209 entries of the kind
  COMPLETE, and 45 of them name Debian and no other license. The page gives that count, the day it was taken, and
  asks which ten were taken.
- Five claims about other projects stood as fact. The strategy page gave a version with nothing behind it and a count of
  build accounts that nobody had taken: the version is what the strategy's own status line says, and the
  count is gone. The BusyBox answer asserted its license, and quotes the project's own license file now. The
  OpenSSL certificate row gave a date and a list of tested systems that no record here holds; it says what the
  certificate page says, that this system is not among those tested.
- Fifteen rows of the wider-use catalog carried the same defect, in a table of open questions rather than in
  prose: "TVHeadend is not in nixpkgs", "nixpkgs builds it with systemd", "`ludusavi` knows where thousands of
  games save". Each says now what stands behind it. The three package questions were put to nixpkgs: TVHeadend and
  Veyon have no package there, and kmscon is built against `libsystemd` rather than "with systemd". "About 300" is
  the 297 CATALOG and FLAGSHIP entries that the table gives. Zork's release carries its day and its announcement.
  One row was wrong outright: "§6 is written for one seat" is not what §6 says, which gives a person one session and
  says nothing about two screens.
- Three findings were judged and left. A separate pedal having no button is a statement about this system, set
  beside the rule it belongs to, [25.3-2]. A "when Flatpak confines programs" clause gives the condition under
  which a rule applies and asserts nothing by itself. The firewall row says what this tree has and what a built
  system would show.

Two checks came out of the reading, both of them classes rather than instances. `scripts/docform.py` reads every
table row of every markdown file against the header of its table now: two rows the reviewers found by hand carry a
field more than their header, so the rendered page drops a cell and the text a person reads here does not show it.
Its selftest places a good table, an overflowing row, a short row, a quoted table and a row with no delimiter under
it, and a fault injected into a copy of the whole tree turns the gate red. The same file checks that every section
in the text stands in exactly one group of `SECTIONS.md`, with three placed breaks of its own: a section in no
group, a section in two, and a group naming a section the text does not have. That check found the list present in
this tree and absent from the tree that runs the shared gate, which held the text, the register and the gate as
links and no link to the list.

The corrections are `4bb764e` and `5d3009f` for the first two findings, `4540e6d` and `8d88049` for the
fifteen rows, `e46528b` for the table check, `8b05157` for the groups check, and `97b205b` for the link and the
declaration its arrival required.

## The companion pages and the indexes

Two reviewers finished the reading of the reviews folder: one took the two pages that travel with it, the games guide
and the evidence inventory for SP 800-171, and one took the three index pages, the sections list, the map of the docs
folder, and the reviews index. The indexes returned SIGN-OFF: every relative link resolves, every count a page states
matches the files it counts, and every closed set in the sections list matches the section that defines it. The
companions returned FIX-FIRST with four findings, and each was real.

- The games guide said the `nixpkgs` column of the games table holds a package name or "no". Eight rows hold "?", which
  the same page defines as nobody knowing it. The column's description says all three now.
- The guide's EmuTOS note gave a license and a purpose with nothing behind either. Hatari's own document carries
  both: EmuTOS is "a replacement for the TOS images needed for using the emulators", under the GPL. The note quotes
  that, names the file it came from and the day it was read, and records that nixpkgs carries no package for EmuTOS,
  which was checked the same day.
- The guide's C-Dogs note said the nixpkgs recipe does not remove the Wolfenstein 3D data, and the recipe shows it: one
  patch step that fixes interpreter lines, nothing removed. The note names the package file and the day it was read.
- The evidence inventory states that its evidence column follows from the class of each row, and six rows broke that:
  three rows of one class and two of another carried the artifact of a mechanism, and one row classed as assistance
  described what the system's own network separation does. Each row follows the rule now, the class totals moved with
  the one row that changed class, 173 and 96, and a dated note beside the table names the six rows and why.

The index reading measured that every relative link on those pages resolves, and that measurement is a standing check
in `scripts/docform.py` now: a relative link in any markdown file that points at a file the repository does not hold
is reported. One lesson went into it, learned the hard way: a page reached through a link IS the file at the other
end, so a tree that mirrors another by links does not report every link in it as broken. Its selftest places a link
that resolves, a link to a page that is gone, a quoted link, a link with a place after it, and a page that is itself
only a link to another file.

A studio standard asks sixty words at most to a paragraph on the pages a reader meets first, and nothing read that
rule until the studio's gate did. Twelve paragraphs on the three entry pages were over it, the largest at 104 words.
Each now breaks where its second topic starts; no fact, number or link changed.

The corrections are `71c8e01` in the tree that holds the sources and `b5ea064` for the two pages written from them,
`f0eb0e6` for the paragraphs, and `87c6e80` for the link check.

## The guard on this tree's own publishing

The checks this record leans on had four defects of their own, and a reviewer found them one after
another, all in the same rule.

The guard refuses a push that would publish private text: a path of this computer, a secret, the name
of the tree that holds the sources, or the name of an AI tool. A studio standard requires every
project to keep its working notes out of Git by naming them in `.gitignore`, so the one line that
names them can never satisfy the guard. Exempting the line was the first fix, and it exempted too
much: the whole file was passed over, so a project name, a folder of working notes or a tool name
written there went unreported. The exemption is now a list of the notes files themselves, read only
in the `.gitignore` at the root, and every other line of that file is judged as before.

Three more defects were in the history scan, which reads every commit because a commit that removes a
line leaves the line in the log for anyone to read.

- The file a line belonged to was carried from one commit to the next, so a commit that changed only
  a `.gitignore` widened the exemption for the commit after it. It resets at every commit now.
- A line of content that happened to read like a diff header named the file it was in, so a page
  could carry text the scan then judged as an ignore list. A file name is now taken only from a line
  git writes in header position, and the marker before a line of content is taken off before the
  line is judged.
- The exemption accepted any opening run of characters before a slash, so a `.gitignore` that named
  a path of this computer ending in a notes file was passed over by the very check that exists to
  catch it. A prefix is a relative step below the root now: a path that starts at the root, at a home
  directory or above the root is reported whatever it ends with.

Fifteen cases were then checked one at a time against the finished rule, five of them the rejections
above and the rest the paths that stay exempt, among them a relative path below the root and a
`.gitignore` that itself sits below the root.

One limit is worth recording, because it caught this record's own commit. The scan reads a commit
message body as if it were file content, so a message that named the notes file was refused. The
refusal was right, since a message is published with the tree, but the report named no file and gave
no sign that the line had come from a message, so a reader would go looking for it in the files. The
message was reworded and the report still wants a label.

The four fixes are `f01d4b0` and `19f208d` in the tree that holds the sources, and the ignore line
itself landed here as `2e20ea2` once the guard stopped refusing it.

## Which rule the others wait on

The gate sorts the 706 rules the text marks not met into the act that clears each one, and it says nothing about order
inside an act. Order matters where one rule cannot be met until another is: a report that must show a version, a menu
that must refuse an older bootloader, a boot entry that must ask for the recovery key. Each of those is stated in its
own paragraph, and a reader has to notice the dependency and hold it in mind.

`python3 scripts/docform.py --keys` reads the register for a rule number that stands inside another rule's text and
prints the gate rules that are named that way, the most named first. Of the 706, 51 are named by another rule that is
also not met. Four name [18.10-7], the rule that a generation with a known flaw must be stoppable from booting:
[18.10-26], [18.10-38], [18.10-44] and [5-10]. No other rule gathers more than two.

What the report cannot see is written beside it in the script. A rule counts as waiting on another only where that
number stands in its own text, so a debt told in a paragraph, as most of them are, is invisible to it. The count is a
floor and not a total, and saying so is the difference between a measurement and a claim.

The mode is `68e0d9d` in this tree. It arrived with a paragraph in ROADMAP that names [18.10-7], and with a row in
AGENTS.md for the question it answers.

## A count that had moved under the page

The other rule-state counts in the reader pages were then checked one at a time against the register, and each held at
the commit that made the correction: 315 met, 706 not met, 157 checked in part and 82 not checked add to 1,260, the gate
splits those 706 into 397 that hold the first release and 309 that can wait, and 51 of the 706 are cited by another
not-met rule. The register has moved since, because [25.3-19] turned not met, and the section Two implementation
readings corrected their evidence states what it holds now. A count of dated results was dropped: its counting rule was
never written beside it, so nobody can reproduce it, and a number nobody can check is worse than none.

## The gap that a one-at-a-time reading would never close

A check in the register says how somebody would look. [18.10-7] had none, and that was taken one rule at a time; 547
gate rows had none, and one at a time is not a plan. So the population was measured before a single cell was written.
Of the 547, 214 name both a file and a command in their own recorded result: the way to look was found during the
reading that moved them to not met, and never written into the column beside it. 57 name only a claim of absence, 11 a
command alone, 7 a path alone, and 258 name neither. By cause, 273 of the 547 are the class the roadmap calls nothing
started yet, 173 are a fault in what this project already writes, and 56 wait on the first signed release.
That split decides where the work is. A row whose result names the file and the command is clerical: the reading
happened and its apparatus was not kept. A row whose result names neither was never looked at with a command, and
inventing one would be a claim about a system nobody has probed.
The three largest families among the 214 were taken first, one coherent subject each: the generation (ten rules of
19.7), the service graph (eight of 0.7) and the status report (eight of 9.2). Twenty-six checks, each written from what
its own reading recorded, and each naming what it would see: a declaration in site/base/default.nix, a field in
site/status.nix, or the run of scripts/boot-trial.sh that would settle it.
The status report rows are the clearest case. Five of them carried the identical sentence, that site/status.nix carries
no field for the state the rule asks about. Read together they are one observation and not five: the report emits none
of the fields §9.2 names. Each check now says which field and which service state would show it, so a run against a
built machine settles that rule and not its neighbor.
185 of the 706 gate rows now carry a check, against 156 before this pass. The remaining 521 are 233 that hold the first
release and 288 that can wait past it, and they wait on the implementation tree and a built machine rather than on this
one. Nothing was written for them that could not be run.
The register change is `b53500e`, and --register reproduces the edited file, so the twenty-six checks are not a hand
edit that the next regeneration would drop.
The pass then went on to the two largest families left, the posture report (twelve rules of 18.10) and the fault object
(nine of 26.1), which brought the count to 206 of the 706. Both families are the same shape as the status report: the
reading records that a field is absent, and the check says which field and which surface would show it.
One of the twenty-one is worth naming because it is the only place the class was wrong. [26.1-6] asks that the same
crash get the same kind on every machine and that crashes in different places get different kinds, and its reading ends
by saying that is "what the paragraph says", which is not a finding at all: the paragraph is what the rule asks. The
check now says what a run would have to show, which is two crashes at different places giving different kinds, and an
abort whose place is not found told apart from one in the C library. A reading that concludes the text means what the
text says has verified nothing.
Sixty-four rows are done and 148 of the class remain. They are clerical in the sense that the apparatus was found and
not written down, and none of them can be closed from this tree: every one of the sixty-four ends in a run against a
built machine, and forty-seven of them in a field that site/status.nix does not emit. That is the honest shape of the
remainder, and it is why the count moved while the gate did not.
The two commits are `b53500e` and `18d9194`.

## A reading that contradicted the page it came from

The sweep for readings that conclude nothing found one pattern and one real fault. Sixty-three results begin "the same
reading", and each continues past the colon with a specific finding, so that is a cross-reference to the pass that
established it and not a restatement: it is legitimate and stayed. Three more deferred to the paragraph with the words
"which is what the paragraph says", which adds nothing after the finding has been stated, and they are rewritten to say
what was read.
The real fault was in five rows of section 9.2, and it was mine. Each said that saxum-status emits none of the fields
section 9.2 names. The page says something narrower and true: the report lacks supervised, satisfied, last_exit,
death_tally and permanently_failed, reports ready for a service that declares no readiness, and reports up for a
oneshot. Reading site/status.nix at the current pin shows the page is right: the report takes up, ready, pid and
for_seconds from s6-svstat, sets up for a service that is not a longrun from the boot down list, and records a probe
that failed without raising it as a fault. So the register contradicted its own source, which is the one thing a
register cannot do.
Each of the five now names the lines that show it: 86 to 94 for up and ready read apart, 76 to 82 for the oneshot, 97 to
102 for the probe that failed, 499 to 525 for the fault list it never reaches. The states did not move, because they are
taken from the page and the page was right. What moved is that a reader can now go to the file and check the reading
instead of taking a paraphrase on trust.
That correction then found a defect in the checker. The row for [9.2-3] says that a oneshot succeeded, and docform
refused it for citing cceeded, the seven letters inside that word being all hexadecimal digits. Any word of a to f
letters, seven or more of them, was read as a commit: acceded, defaced and effaced are all such words, and all of them
would have been refused. A hash now has to stand between characters that are neither letters nor digits. A word made
only of a to f letters still reads as one, which no shape can tell from a hash, so the comment beside the pattern says
so and the writer chooses another word.
The checker fix is `4c92b24` and the five readings are `1ff2bc4`. Two arms hold the first: a hex run inside a longer
word is not a commit, and a hash inside brackets still is.

## A field whose depth depended on a policy that may not exist

The register said the status report emits none of the fields section 9.2 names, and five rows were traced to that. The
implementation session answered from what the supervisor provides: last_exit is in the supervisor status call already,
satisfied lives in a second state directory, supervised is the machine declaration and not the supervisor, and
permanently_failed follows from a supervisor that stopped wanting the service. Four are that session work, and one of
them, satisfied, is already ruled on by [9.2-2], which forbids concluding it from up in either direction.
The fifth is the text one, and not in the way the field list suggested. The table gave death_tally as recorded deaths,
with a depth as far back as the restart policy needs. [0.7-37] says a service may have no restart policy at all, and for
such a service the clause that bounds the depth has no referent: the field applies, and what it asks for is undefined.
The row now says that where a service has no restart policy, the depth is the count and the time the system declares,
which [0.7-37] requires of every system anyway.
That distinction would have been easy to get wrong. [9.2-4] already says a field that does not apply must be reported as
not applying, and it would have been tempting to let it cover this. It does not. The field applies to every service; it
was the bound on its depth that assumed a policy. Calling that a field that does not apply would have told an
implementation to leave a tally out where the text wants one kept, to some depth.
The text fix is `a62eb5f`, and the register regenerates unchanged beside it.

## A check that three measurements refused to support

The pass before this one ended by naming the gap I would close next: five rows of section 9.2 had drifted from the
paragraph they were written against, and nothing compares a register result with its page. The obvious instrument is a
mechanical rule, that a result asserting an absence must name where it looked, since all five drifting rows asserted an
absence and named nothing.
So it was measured before it was built, and the measurement is the answer. Three probes, each differing from the last
only in its own pattern, counted the rows that assert an absence and name no file, line, rule or hash: 108, then 95,
then a third that sorted the same population by what it cited instead and put 190 in the bucket that cites neither. The
second probe had to widen for a bare `site/`, because the first required a path to continue past its slash. The third
still missed `site/manifest.nix`, because its list of program names did not happen to include it. Each probe was wrong
in its own way and none of them was wrong about the register.
That is the same fault this record already describes twice: a verification that encodes the shape of what it looks for
is blind to the wrong shape, and a count that moves when the matcher changes is a fact about the matcher. A rule built
on that pattern would have failed a hundred rows that are sound, and the first person to run it would have learned to
ignore it. It is not in the checker, and the reason is written here so that the next session does not build it either.
What the probes do establish is smaller and worth keeping. Of the 318 not-met results that assert an absence, 66 say
which search established it and 62 name a program or a target. The rest state the absence in the words the reading used,
and no shape distinguishes those from the five that had drifted: the five were caught by reading the page, which is the
one method this record keeps recommending and the one no checker here replaces.
The proposal is therefore withdrawn rather than deferred. Nothing in the checker changed, and no row of the register
moved.

## A check that names a file nobody has

The register had two halves that never met. A check cell says how somebody follows a rule, and nothing in the tree read
one as a claim about a file. So the pass before this one wrote 47 cells, and one of them named site/kconfig-cascade.nix,
which has never existed in the implementation or anywhere else: the git log of that repository has no entry for it,
added or deleted. The cell named it beside the file that does the work, scripts/test-xdg-cascade.nix, and a reader
following the check would have gone looking for a file that was never there.
That is the class this record keeps finding, and this time the instrument is cheap. docform now reads every check cell
for a path with one of the folder names the two trees use, and reports each one that stands in neither. It found the one
phantom among 367 citations, and none is unresolved now. The cell names the test script alone, with the command its own
header gives and what it refuses: a file shipped into etc/xdg with no delivery kind recorded.
Two things keep the check from being the kind this record has twice refused. Its population is a fact about the files,
not about the pattern: a path either resolves on disk or it does not, and no widening of a list of folder names turns
one into the other, which is exactly what three probes did to the absence-claim count. And where the implementation is
absent the check asks nothing and says so on stderr, in the same way docform already treats the systemd parts and the
published history, so a reader with only this repository gets a statement rather than 366 failures.
Its four arms are a path beside the register, a path in the implementation, a path in neither, and a tree with no
implementation beside it. The third is the break the check exists for. The change is `a190a33`.

## Every rule number the text cites names a rule

The text is a 12,000-line document whose whole value depends on a bracketed number sending a reader to a rule. Nothing
read those brackets as a claim. The checker validated the numbers a rule gives itself, the parentheses of a Not met
paragraph, and every relative link between files, and it never asked whether [18.10-7] in the middle of a sentence is a
rule at all.
It was measured before it was written. The text cites 1,902 rule numbers, of which 1,261 are distinct, and one of those
named no rule: [6.3-6], cited in the change note for 0.14 as the rule that was retired into [6.3-7]. Appendix D lists
it, so the citation is correct and deliberate, and a check that refused it would have been wrong. Nothing else was
unresolved, no range promised a member that is not a rule, and no bracket in the text holds a section number with no
rule number in it.
So the check allows two sorts of number, a rule that exists and one Appendix D retired, and reports the rest. A range is
expanded into the numbers it promises, because [1-2] to [1-5] tells a reader there are four and may name three. The
bracket with no rule number in it is reported as well: that is the form an earlier sweep missed, whose pattern required
the dash and so could not match a bare [18.4].
Two of the six selftest arms caught defects in the check itself before it ran on the text, which is the argument for
placing them. The first draft read the wrong pair of groups out of a range and would have expanded every range to
nothing, reporting only its last number, while the text would still have read clean. The second had a stray parenthesis
in its pattern, so a bare section number would have passed as a rule name. Both were caught by the arm and not by the
document, which is exactly backwards from what a green run on the document would have suggested.
Everything the check establishes is on disk: a number is in the register or it is in the Appendix D table, and no
widening of a pattern moves either. That is the difference between this and the absence-claim rule withdrawn two
sections above, whose count moved with every probe.
The change is `d049599`.

## The limit the guard section left open, closed

That section ends by saying that a finding named no file even when the path was in hand, and that the report wanted a
label. Both are done, and the second was the larger fault.
The guard carried each commit message into the patch stream behind a plus on its first line and nothing in front of the
rest, which is the shape of the text of a file. Two things followed. A finding printed the commit and the private text
and never the file. And a message line beginning with a dash or a space was skipped the way a removed or unchanged line
of a file is, so a message could carry a path of this computer as a bullet and pass unread. A plus line was judged as
content, so it was caught, but reported with no sign that it came from a message.
There are two reads now, each holding one kind of text: the patch stream carries files, and the messages come from a
read of their own split on a NUL, which git refuses inside a message. A finding from a file names the file, and a
finding from a message is reported under its commit and named "the message". Over the public repository the two reads
parse 338 commits and 338 records, so nothing is dropped.
That population reading is a fact about the corpus and not about the reader, and the session that holds the rest of the
studio said so before it was written down here. So the arms were planted instead, and the reader the change replaced was
put back to check them: a message body opening with a dash, with a space and with a plus, three commits, each asserted
to give one finding naming the message. Against the old reader the file arm fails first; with that arm taken out, the
dash arm fails, giving one finding where two are expected, and the same reading gives nothing at all for a space and a
finding with no message in it for a plus. Each arm therefore fails where the subject executes, which the population
reading could never have shown.
The change is `f38e7de` and the arms are `40e7e66`, in the tree that holds the guard.

## Three cold reads of the page itself

The audits above read the documents around the specification and the pages it generates. What had never been read cold
was the specification itself, section by section, by a reader with no stake in how it reads. Three readers took sections
0, 6 with 9, and 19, each with the same brief: name every place where a competent implementer would have to guess, and
rule out everything that is only an implementation gap, which the page records on purpose.
They returned nineteen findings between them. Three were the same fact read twice by two readers, so nineteen findings
made sixteen distinct. Two of those did not survive a check against the text: one held that a role can be required
without the text saying what makes a role required, and the text says; the other wanted a number justified where the
text already gives its reason. That left fourteen, and every one of them named a real fork: two readings of one
sentence, both grammatical, producing different systems.
The worst was in the boot rules. [19.7-26] restarts a machine when the confirmation test has not passed within a
declared time, and [19.7-17] requires the test to wait for a time the implementation declares. Nothing said which time
is longer. Read one way, an unattended machine restarts into fallback before the test can possibly pass, and every
update reverts itself, silently, forever. One sentence settles it: the declared time before restart MUST be longer than
the hold time. The one-start trial had the same fault, stated in step 1 as one boot and in [19.7-33] as surviving a
first passphrase wait; the text now says a restart by panic, watchdog or timeout does not use the start up, and
[19.7-29] is what ends a trial.
The rest are smaller and the same shape: [6.3-4] rooted the per-user tree in a directory it never named, and the
implementation has always used /run/six/user; [9.2-17] and [18.2-7] each spoke of a declared number and a declared time
for failed logins, and now share one window; [19.7-29] held the selection by the firmware only, which on a BIOS machine
is impossible and made the rule dead there, so it names the bootloader of [19.7-36]; step 1 of the confirmation sequence
promised FALLBACKBOOT at every boot after the new one, which contradicted the trial it introduces. [0.7-29] demanded
every service declare a limit, while [0.7-23] gives the undeclared the kernel limits; the demand is now only on a
service that needs more than the kernel allows.
One rule was read as a finding and left alone on purpose: [19.3-4] refuses releases older than a time the project
declares, and the reader wanted the place named. The place is the signed statement of [19.3-3], and its fields are
closed; adding a freshness age is a policy decision about the project's own releases, not a wording fork, and it is not
taken here.
The texts of eleven rules changed, and three passages that carry no rule number: the first step of the confirmation
sequence, a new paragraph on restart, and the retention paragraph of section 19.8. No state moved, because a rule that a
reader could not implement is not met either way; what moved is that the two readings are now one. rule_register.tsv and
rule_gate.tsv are made again from the page, and three review pages are packed again from them. The change is `852dd35`.

The rest of the page then had the same treatment, in four parts: sections 1 and 2, section 3, sections 5, 16 and 17, and
sections 7, 8 and 10 to 15. These readers found far less. They returned seven findings and dropped thirty-two after
checking them against the text, because another rule already answered them or because both readings led to the same
system. Most of the sections came back with nothing at all.
Five of the seven are repaired here. The largest was in section 2.1, where a block headed for the system bus carried two
rules that only make sense on the session bus: a daemon run through s6-sudod behind a check that admits one user, and a
bus that accepts UpdateActivationEnvironment, reports success, and changes nothing because a session cannot add to its
own environment. Every rule now names its bus, and the heading says that a bus asks for the service.
The other four are small. [17.9] said that the machine declaration carries the accounts and the values of section 25.6
only, while the table in the same section gives it the storage layout, the early drivers, the software, and the devices
that can hurt somebody; it now points at the table. [3.1-14] asked a setting that both sessions can carry out to hold in
both, which can mean one value or one effect, and now says that a change made in one session applies in the other.
[14-13] said that one worse than in the release before must be explained, where one could be the figure or a single kept
measurement, and now says the figure. [2.1-24] let a person hold back the notices of one program without saying whether
its urgent ones go too, and now says that they stay.
Two are left alone. [3.3-4] leaves a wait to a time that is declared, and only the machine that waits can declare a time
it waits, so the other reading cannot be built. [2.1-31] asks a browser choice to say how much is loaded, which can be
memory or network traffic; either is a true thing to show, and which one belongs to whoever writes that page rather than
to a reader of this one.

## A field that had no value once its process stopped

[9.2-1] said that `ready` must not be concluded from `up`, and that a service that declares no readiness reports none.
It did not say what a service reports once its process has stopped, whether or not it declared readiness. Appendix C.3
shows such a service, `chronyd`, with `ready` null, beside a note that null means the service declares no readiness. The
example therefore asserts something about `chronyd` that the page never establishes, and an implementation that reported
`false` for a stopped service would satisfy the rule as written. A surface reading `false` would show a dead service as
one that is still starting, which is the reading that [9.2-1] exists to prevent.

The rule now says that a service whose process is not running reports none, and that `false` means a process that runs
and has not signaled yet. The note beside the example says the same. [9.2-4] already asked a field that does not apply
to be reported as not applying, so the repair names the case rather than adding a requirement.

## A component name with a space in it

The table in Appendix B.6 gives the reason for each component that was chosen. Its row for s6-portable-utils read
`s6-portable- utils`, with a space after the hyphen. The column is read by a person and matched by any tool that looks a
package up, and neither finds a package by that name. It is corrected.

The table is the only place in the page where the name appears split.

## Nine sections read cold for the first time

The rest of the sweep covered sections and appendices that no reader had looked at: section 4 on AUR translation,
section 12 on hard constraints, section 13 on risks, section 20 on hardware enablement, and appendices A, B, C, D and E.
They returned the two faults above and nothing else.

Section 20 was the one expected to yield the most, being the longest of them and full of claims about hardware. It held
up. Its rules already name who acts, what is checked, and what happens when the check fails, and each known gap is
recorded as not met where it belongs. Section 4 and section 12 are short and add no rule that another section does not
carry; section 12 says so itself. Appendix A and Appendix D are tables of provenance and of retired numbers, and the
checks that read them are the ones that would catch a fault, not a reader.

The two citations in section 13 were tested rather than accepted. It says that section 25.4 rules out elogind, and
section 25.4 does, in two places. It says that the message bus launcher hands a start request to systemd and nothing
else, which is the constraint that section 6.2.3 builds the bridge to answer. Both hold.

Register state was unchanged at that commit: 315 met, 706 not met, 157 checked in part, 82 not checked. The register and
the gate are made again, and the index of the built page gains one entry. The change is the two repairs and this
section.

## Two rules that read a class out of its own requirements

[18.3-1] said that all system packages must be built in the Nix sandbox, reproducible, and hash-verified, and then gave
a second block headed AUR-translated packages with two different requirements and no word about whether those packages
are inside the first set. Read one way, an AUR-translated package is a system package and carries all five; read the
other, it is an exception class that owes only the two. An implementer reading the second could ship a package that was
never proven reproducible, and nothing in section 4 or in the reproducibility rule says which set it belongs to. The
rule now says that an AUR-translated package is a system package, so the five requirements apply and its two extra ones
come on top.

Section 22.4 had the same fault in the opposite direction. [22.4-3] forbids this project from compiling a web browser,
and the paragraph beneath it says that the project compiles the two browser engines, because nobody publishes a build of
them that fits, and that a program opening pages with one of them counts as a browser. That last sentence, read
literally, makes the engines browsers, which the rule forbids compiling, which contradicts the paragraph that says they
are compiled. It now says that an engine is a library and not a browser, that the rule therefore does not reach
compiling it, and that the rule does reach a program built on one.

## Where the replacement key travels

[18.3-42] makes every installed machine carry the public half of an emergency key, which signs one kind of message: do
not trust this key any more, and trust that one. The rule warns in the same breath that a key added afterward comes in
an update, and that the thief who holds the stolen key can sign updates. [18.3-44] then says that a machine reading such
a message must accept the key that the message names in its place. Neither says whether the message carries the
replacement's public half or only its name.

Read one way the message is self-contained and works on the machine with no network, which is the machine that most
needs it. Read the other, the replacement arrives in an update, and an update is the channel the rule has just called
untrustworthy, so the thief who caused the withdrawal supplies the next key and the emergency key has bought nothing.
The rule now says that the public half of every key the message names travels inside the message.

[18.3-51] already pointed the same way, since it requires each message to name every key withdrawn so far and every key
trusted now, because a machine may never see the one before it. A machine cannot check a signature by a key whose public
half it was never given, so the requirement only holds under one of the two readings. The repair says out loud what that
requirement implies.

## Ten rules that named a thing twice, or named two things at once

The last stretch had nine readers over sections 18 through 27, which no reader had taken cold before. They returned
twelve findings between them, and ten are repaired here. Section 18 alone took four readers and yielded the most, as its
size suggested it would.

Four of the ten name something twice. [18.10.1-7] says the kernel parameter lsm= must name every wanted module, then
says the list is landlock, lockdown, yama, integrity, apparmor and bpf; the list can be the one that must be named, or
the kernel's own list that the parameter replaces, and a deployment that reads it the second way may enable fewer than
six. The rule now says which list it means. [18.12-12] set a child's limit by programs, kinds of content and hours,
where section 18.12 opens by granting every limit an end day; the rule now says the day may be named. [18.10-45] said a
signed file must use only the command line and the initramfs inside it, which reads either as what a bootloader may take
from the file or as what the file may contain. The second reading forbids sealing a kernel in the file, which [18.10-42]
and [18.10-48] both require, so the rule now says the bootloader takes them from inside the file and from no other
source. [18.10-41] left a looser privilege setting attached to whichever of two nouns a reader took from the previous
sentence.

Two are collisions rather than ambiguities. [25.4-10] required every process of a session to be inside its control group
and, in the next sentence, required the login to go on when that group cannot be made, which leaves an implementer
between two MUSTs. The rule now carves out the first process of that login and keeps the rest absolute. Section 25.3 had
the same shape in the opposite direction: [25.3-19] says access to a camera or a microphone must end for a program that
has the device open already, while the prose beneath it says a changed permission counts only when a device is opened
and that a program recording without PipeWire does not have to let go. That prose is now marked as the present
behavior, and the rule is recorded as not met, because nothing on a built edition ends that access.

Section 25.15 had a rule that could be read as an ordering of boot. [25.15-5] said services that take data from a
network or from strangers must come first, where every other rule in the subsection is about confinement; read as start
order it would contradict the model that services start with the machine. It now says that among the services that need
confinement, those are confined first.

Two findings were dropped after a check. [18.10-22] forbids a program that a person starts from becoming root without a
password, and the posture table grants passwordless doas for root; the rule's own next sentence requires a deployment
that allows it to declare it, and the posture is that declaration, so the two agree. [24.4-6] asks for an amount of
space to stay unassigned without naming where the amount is declared; the page's section on how to read it says that
where the document is silent the builder chooses and records the choice in the implementation, which is what makes a
declared amount workable here, and several other rules rely on the same provision.

A rule that turns not met does not enter the gate by itself, because rule_gate.tsv only ever keeps a row the editor
placed. [25.3-19] therefore needed its act named by hand, in the row for what this project writes and gets wrong.
Register state moved for the first time in this stretch: 707 not met and 156 checked in part, and the numbers in
ROADMAP.md and its table of acts follow the measurement rather than the reverse. The paragraph that counts the rules
another rule waits on also moved, from 51 to 53, which is what python3 scripts/docform.py --keys prints.

## The last three sections

Three ranges were left when the last round closed: section 9.3, section 26, and section 27. One reader took each. They
returned five findings, and all five are repaired here. With them, every numbered section from 0 to 27 and all five
appendices has had at least one cold read.

The worst was in section 27, and it is the only high-confidence finding of the whole sweep. [27.4-16] said a record must
begin with the version of its form and with its length; [27.4-24] says a copy counts when that copy's length agrees with
its own first field. In that order the first field is the version, and a length never agrees with a version number, so
either no record ever counts and no generation can be committed, or an implementer silently reorders the two fields
against the rule they were told to follow. The record now begins with its length, which is the only order in which a
truncated copy can still report how long it should have been.

Section 9.3 gave one description of the desktop to every program, and a permission table that keeps window titles and
contents behind a permission. The description was never told to leave them out, so an implementation that described
windows fully would hand every program the content the table reserves, and one that described only their structure would
not. The rule now names what the description leaves out.

Two more in the same subsection. [9.3-12] said that a sealed assistant may keep what the person asks it to remember,
with the assistant as the subject, and in the next breath promised that the person could read and erase every note; read
one way the note dies with the assistant, which makes the promise empty. The rule now says the desktop keeps the note.
[9.3-15] required a person to agree before a sealed assistant hands text to another program, qualified by the other
program possibly having a network, which invites an implementer to skip the agreement whenever it can tell that the
program has none. The qualifier is gone, because the hand-off itself is the act the person is being asked about.

The last is in section 26, where a fault is named by the thing that failed, the disk it is on, and the boot it was
recorded in. [26.2-1] then said the identifier must be the one section 3.8 puts on every log line, which reads either as
the fault's whole identity or as the boot's share of it. Read the first way the list above it describes metadata rather
than identity, and two faults in one boot cannot be told apart. The rule now says the boot identity is added to the
identity of what failed.

Fifteen candidates were dropped across the three reads. In section 27 they were a recovery rule whose both readings gate
the same verification, an aside about how another filesystem stores equal blocks, and three groups of retention and
deletion rules that constrain the same action. In section 9.3 the narrowing clause that may act, the
screen-versus-window overlap in the look row, the phrase the same checks, and one unresolved antecedent that the
surrounding rules settle. In section 26 an error class the system cannot see until it sees it, a quota that reads the
same either way, and four candidates that resolve themselves in their own sentence.

Register state is unchanged: 315 met, 707 not met, 156 checked in part, 82 not checked. No rule in these five moved
state, because each already recorded its gap. The register and the gate are made again, four review pages that quote
these rules are packed again, and the page and the book are built: 245 headings, 401 index entries, 203 unmet
paragraphs, 10 undecided.

## Two implementation readings corrected their evidence

The implementation readings for [23.2-7], [23.2-10], [23.2-16], and [24.5-9] were checked against the named files. The
bus activation files are removed for the three services named by [23.2-7], while the remaining comparison is still a
hand-kept runtime list. The five services declare `notification-fd` at `site/base/default.nix:12505`, `12538`, `12595`,
`12961`, and `13026`, and set `timeout-up = 30000` at `12511`, `12539`, `12596`, `12962`, and `13034`; the readiness
check remains a person-run check and its baseline still permits eleven funnels without readiness. The store-path test
declares a subset, while `test-service-deps.sh` checks store references in generated service scripts. The KDE settings
test records delivery kinds, but it reads only `saxum-kde`; the XFCE assembly at `site/base/parts/xfce.nix:294-310`
still has no corresponding record.

The page-driven states did not move. The register cells for [23.2-10] and [24.5-9] were refreshed from the current line
numbers and changed to say `part`; their state remains `not met` because the page's `Not met` paragraphs still name
them. The check for a phantom path also caught `site/consolekit2.nix` in the result for [20.4-6]. The implementation
holds that file at `scripts/consolekit2.nix`, so the result now names the file that exists and the current line numbers.
An attempted widening of the path check to result cells was rejected after it reported four deliberate statements that
absent files do not exist; the existing check remains scoped to runnable check cells.

The recorded state remains 315 met, 707 not met, 156 checked in part, and 82 not checked. `docform.py` and its selftest
pass, Vale reports zero findings on the specification, roadmap, and report, the consistency check reports zero gating
findings, the review handouts are in sync, and the public-tree check reports nothing found. No page text changed, so the
page and the book were built again to the same output: 245 headings, 401 index entries, 203 unmet paragraphs, 10
undecided.


## The review pages read cold, all sixteen

Five readers took the sixteen review pages without the sources they are packed from, the way a reader meets them. Every
one returned findings. Twelve survived a line-level check and are corrected in the sources. The rest were claims about
another project whose address the page does not carry, and adding one means a fetch this round did not make, so they
stand as written and are recorded here as still open.

One was a contradiction rather than a wording. The row for 32bit-19 on the C library page said the smallest machine was
tested already and cited [14-16]. The same page quotes [14-16] as not met, and the register agrees with the page,
because no edition states its least memory and storage ([17.7-2]). The row now says that the machine is the one [14-16]
names and that it has not been tried.

The counts about SixOS stood on every page with no address, and left open whether the extra sixty commits sat inside the
total. They were also counted at the wrong population: the clone's tip carries 594 commits, and the revision the pages
name is `26c564b4` of 2026-10-28, which carries 671. Counted there on 2027-01-01: 671 commits, 609 under the name Adam
Joseph, 60 under Adam M. Joseph, and 2 under other names. The row now gives that revision's numbers and the address they
were counted from.

Six sentences carried a pronoun or a comparison with two readings. That the text console works without any of them could
mean without terminals or without desktops. A package that builds the same twice could mean bit for bit, or merely
succeeding on a retry. The room for a third desktop read as arithmetic or as a claim that a third desktop fits. Four
people who sign each game do not exist read as a missing panel or as no game being signed. One honest sentence is better
than a number, and it does not sort a list left its own subject open. On the storage page the sentence that begins It
has checked the ideas named neither the ideas nor who checked them. Each now names its subject.

Three more said something other than what they meant. Revisions 2 and 3 of NIST SP 800-171 are answered by this
specification and not both followed, which named no follower. The secure-boot page described a signed kernel started
with an initramfs that nobody had signed, which reads either as a signed kernel that booted with an unsigned initramfs
or as one that did not boot at all; it now says that the kernel was signed and its initramfs was not. And the space page
asserted that a list of the parts a server contains and no service uses exists and is in the hand-out. No such list
stands in either tree, so the row says now that the list is the first step.

One sentence in the shared front matter promised that an idea number from another subject, such as HW-6, is explained at
the end of part 7, and no page ends with such an explanation. It says now that the number belongs to that subject and
that the subject's own part explains it.

## Sixteen rows that recorded a reading and named no instrument

A rule whose state is not met is allowed an empty check column, because the text itself says the rule is not met.
Sixteen rows used that license for something else: each said part in its result, which records that a reading ran, and
left the check column empty, which is the column a reader looks in to find out what ran. Each now names the instrument
its own result already described, and every path written was checked present in one of the two trees before it went in.
Two rows stay blank, [3.6-2] and [18.3-59], because neither result names an instrument at all, and inventing one would
be worse than the gap.

Rows without a named check fall from 498 to 482. The four state counts do not move, because a state is what the text
says and not what a row records: 315 met, 707 not met, 156 checked in part, and 82 not checked. The change is `fe58efb`.

## The check reads the citations a result makes

A result cell can send a reader to a file and a line, and nothing read that as a claim about a file. Row [20.4-6] cited
`site/consolekit2.nix`:309, which stands in neither tree. The file is `scripts/consolekit2.nix`, and the row now says so
with the current line numbers.

The check reads two shapes and not one. A path in the check column has to exist, as before. A path in the result column
has to exist only where a line number follows it, which is the shape that sends somebody to a place. A bare path is left
alone, because a result may name a file to say that it is not there, and four rows do exactly that.

Both directions were measured rather than assumed. Replaying the old text of [20.4-6] against the new check reports that
the row cites `site/consolekit2.nix`, which is in neither tree. A made-up row whose result says that a file does not
exist reports nothing. The register as it stands reports nothing, and its check and result columns hold 125 citations of
the second shape, every one of them to a file that exists and a line inside it. The selftest places a break of each kind
in a temporary register and requires the first to be caught and the second to pass.

`scripts/README.md` says all of this beside the programs, so a reader who wants to know what the checker refuses does
not have to read the code.


## The reference pages read cold, for the first time

The fifteen files under `reference/`, fourteen readings and their index, had never been read by anyone who had not
written them, and they are the pages that make claims about other people's projects. Four readers took them the way a
reader meets them, and every one returned findings.

Most were one shape: a sentence about another project, a version, or a count, with no address and no named record, so a
reader cannot check it. A citation cannot be invented for these, and fetching one is a different act from reading the
page, so each was dealt with in the way its own page already works.

- Where the claim was true of a population the page itself states, the sentence now names that population. The
  comparison page said that none of "the distributions looked at" publishes one document of requirements; it says now
  that none of the distributions named in its own table does.
- Where the count had been read and the record of it was kept, the sentence names the record. The SixOS share was
  recounted at the revision the pages name, and comes with the address it was counted in.
- Where the page asserted something no record on disk supports, the assertion is gone rather than dressed. The nvdriver
  page said that AI systems write much of it, and nothing here measured that; the sentence is removed. The
  service-managers page said that three other managers lack supervision with readiness and added, in the same breath,
  that the sentence came from general knowledge; it says now that those three were not examined there, which is the
  true statement.
- Where a count was zero over a population the page never stated, the population is stated. "No service file had a
  section `[Logger]`" is now "among the Obarun service files read on 2026-08-07, none had a section `[Logger]`".

Two were real defects rather than missing addresses. The service-managers table gave s6 as "60 and 62, all of them",
which puts a count of commits and a count of the author's own commits in the same cell, and "all of them" is true of
neither count; the cell now carries the count that was taken and says that the author's share was not recorded. And the
local-models page said that models which were wrong about three pictures "answered that a wide terminal window on black
was a text console", where "they" could be all three models or only the two that missed every picture; it says now that
the two which missed all three did so.

Nine of the fifteen files changed. The other six came back with nothing, among them the index, the s6 conversion
ratings, whose every rating traces to the named document and version, and the capability reference.

What this round did not do is fetch the addresses these pages lack. A claim about another project with no address is
still a claim a reader cannot check, and the honest statement of that now stands beside it. Fetching them is the next
round's work, not this one's.

## Every rule in section 5 now names a check

Stage 5 of the roadmap asks that the register name, for every rule, a test that exists and the command that runs it, or
what a person does to check the rule and what they have to see. Section 5, the boot path, held more rules and fewer
instruments than any other section: ten of its sixteen rules carried no check at all, and every one of the ten is a rule
about a task a person does with a live medium, or with an installed disk in trouble. No program in either tree does
those tasks. So the check has to be the second kind, and that is what these ten rows now carry.

The rule a check cell obeys was settled before a word was written. A check may name a file, and then that file has to
exist in one of the two trees: `docform.py` reports `CHECKPATH` for a check that names a file nobody can open, because
a check nobody can run is not a check. A cell that describes a procedure therefore names no file, and says what to
prepare, what to do, and what to watch, in the voice the four filled cells of the section already use: [5-1], [5-3],
[5-12] and [5-15].

The ten, and what each has to see:

- [5-4]: two machines that differ; each generation carries the early drivers of its own machine and none that only the
  other declares. Two generations with the same list fail.
- [5-5]: an installed disk, encrypted and not, on UEFI and on BIOS; list the generations, erase a boot entry and write
  it again and start from it, copy a home folder with a colon, another alphabet and a link, and compare. A run in which
  the disk's own program runs is a failure.
- [5-6]: every action waits for the person, and says which disk, which file and which bytes it will write before it
  writes them; the screen is photographed before and after.
- [5-7]: the same actions on a root that cannot be mounted, on a damaged boot filesystem, and on an invalid machine
  declaration; the medium names what the damage makes impossible and does the rest.
- [5-8]: one byte of the image changed, and the medium stops and says the digest differs; then an image and a menu
  exchanged together, under a signed menu.
- [5-9]: the newest release and the one before it; the way the guide names leads to a medium that can still be fetched
  and that carries another kernel and another bootloader.
- [5-10]: a boot file the owner's key signed goes back without a key; a new one asks for the key; a key found on the
  disk is not used without asking; a menu that can start a stopped generation is refused unless it is named and
  confirmed.
- [5-11]: a disk somebody changed so that the medium would run or trust something from it; the medium names what it will
  not take and leaves it alone.
- [5-13]: the repair entry on an installed disk, with no medium at hand; and an install whose boot filesystem has
  no room for it, which has to say so and offer to write a medium.
- [5-14]: a machine that refuses the open console, on an encrypted disk and on one that is not; the recovery key before
  anything is shown or changed, no entry where the disk is not encrypted, and the person told that a live medium offers
  the same repairs.

Each of those is a run that can fail, and each states what a false pass would look like: one list of drivers on two
machines, a medium that trusts the disk it opens, an action that writes before it says what it will write, an installer
silent about the entry it left out.

None of the ten is marked as run. Every one of them is not met in the state column, unchanged, and each keeps the
reading of 2026-12-31 that says what is absent and where. A procedure is what stage 5 asks for beside a rule the system
does not meet; it is not evidence that the system meets it, and the register keeps the two apart.

Rows without a named check fall from 482 to 472. The four state counts and the gate counts do not move.

## Two counts that contradicted the page they described

The patch record rule [18.3-22] asks each patch for five things: where it comes from, what it corrects, the version
it was made for, whether the authors were told, and what has to happen before it can be dropped. Its row said the
patch page "carries 76 rows for the 75 patch files" and that "two entries name that condition in their own text". The
roadmap had just been corrected to 77 entries, 76 files, one patch beside its package, and three entries with a drop
condition, so the two pages disagreed about the same page of the same tree.

The row is now measured rather than counted by eye, and it says so. Of the 77 entries, 37 say where the patch comes
from, 37 whether the authors were told, 8 the version it was made for, and 3 what has to happen before it can be
dropped: `nixpkgs-linux-headers-7.4`, `sddm-no-vt-signals-to-the-session`, and
`nixpkgs-boost-1.93-single-musl-fix`. The reading of 2026-12-30 is kept and the recount is dated 2027-01-01, because
the population moved between them and neither date should be made to stand for the other.

[18.3-59] is the one rule in the register that stands in no act of the gate and still carried no check. The
implementation has `scripts/fetch-patch-sources.py`, which realizes the sources the patch-apply check reads, and it
is not the instrument for this rule: it fetches the packages of one table, not every source of a build. Naming it
would have been an instrument that cannot answer the question, so the row now carries the procedure the reading used
instead, with the address that answers a browser challenge counted as one that does not answer a program.

What is left of the 1,260 rules: 470 name no check. Every one of the 470 has a row in rule_gate.tsv, so no rule stands
in no act at all. That file carries two scopes, and the 470 divide between them: 205 in the release gate and 265
deferred with a cause. Both numbers are counted from the register as this commit leaves it. The four state counts do
not move, and neither does the gate.

The ten procedures were also read by someone who had not written them, before they stood: an acceptance-test
reading of each cell against the words of its own rule. It returned six findings and five were applied.

- [5-14]'s check read the instruction out of a conditional, so a machine that told nobody would have passed a MUST.
  It now reads the installer's last screen and the pages of the guide for the sentence itself.
- [5-5] lost the difference between a boot entry on a UEFI machine and one on a BIOS machine when it was tightened,
  and writing the entry again is a different act on each. Both are back, and the file-name cases stay in [5-12], which
  is the rule that asks for them.
- [5-10] and [5-14] damage a boot file and a disk. Both now say the machine is one that can be lost.
- [5-4] said to read the early drivers out of the initramfs and named no way to do it. It names the way now.
- [5-13] and [5-4] mix a SHOULD with a MUST, and the strength column says MUST because `docform.py` records the
  strongest word in the rule. The column is generated, so a hand correction is lost at the next `--register`; the cell
  says which half is which instead.

The sixth was declined. [5-11] asks that the actions be tested on a disk somebody has changed so the medium would run
or trust something from it, and the audit asked the cell to require the medium to name what it will not take. That
requirement is [5-7]'s, checked there, and a cell that demanded it here would fail a system that meets this rule.

## Thirty-one rules that could not be checked now can be

Stage 5 asks the register to name, for every rule, either a test that exists and the command that runs it, or what a
person does to check the rule and what they have to see. Four hundred and seventy rules named neither. Thirty-one of
them now do, in three groups a reader can act on without a built system of this project.

Every one of the thirty-one is the gate's fourth cause, "a package or service this project writes and gets wrong", the
row the roadmap already calls the one a reader who is not building this can act on now.

**The audit trail, eight rules.** Section 18.10.1 carries its own conformance sentence, "perform the operation and find
its record", and a rule that is loaded is not evidence that it sees anything. Each cell is built on that: the operation
is performed and the record is looked for with `ausearch`. [18.10.1-5] performs the six events of its own list and
reads each record for the six fields the rule names. [18.10.1-14] performs its six and requires a refusal to read as a
refusal rather than as a success. [18.10.1-18] to [18.10.1-20] need a second machine of the owner, and separate what
arrives while an event happens from what arrives in a batch, because only the first is what that rule asks.
[18.10.1-22] logs in three ways and then builds a machine that declares no text, so a text appearing without a
declaration is caught. [18.10.1-12] draws the list of requests from the confined program's own interface rather than
from the requests one run happened to send, which is the fault that rule exists to name.

**The logs and the device groups, thirteen rules.** [3.8-2] starts a service that writes to `/dev/log` with the socket
absent, because a service ordered after nothing loses the line and looks identical to one that is ordered. [3.8-11]
reads one line of every logger and not a sample, which is how a single logger without the boot identifier is found.
[3.8-14] plants a fault with the reader on and with the reader off, so a reader which never runs is told apart from one
that finds nothing. [25.3-13] and [25.3-15] read the group list from the instant a device appears rather than after it
settles, because a device that passes through `dialout` for part of a second is the fault. [25.3-16] runs the same
course in a virtual machine and on a real one and requires a place a person reads, not the firmware's own strings.

**The rest of section 18, ten rules.** [18.6-10] reads every account and group number one at a time against the two
declared ranges, because one account outside a range is the fault and a count of accounts inside it says nothing about
that. [18.4-2] gives each program that shows text it did not make an escape in three places: a log line, a unit name and
a file name. [18.2-12] starts a listener no declaration names and requires it to appear in the report, which separates a
list drawn from the machine from a list drawn from what was declared. The four Secure Boot and guide rules are kept
distinct: [18.10-21] reads what the guide says, [18.10-34] carries each case out in a virtual machine by the guide's
words and adds what it did not say, and [18.10-38] shows three of them by a start rather than by reading configuration.

Instruments already in the implementation were named where they answer the rule and left out where they do not:
`scripts/fetch-patch-sources.py` was not named for [18.3-59] in the round before this one, for the same reason.

None of the thirty-one is marked as run. Every one is still `not met`, and each keeps its reading of 2026-12-30 or
2026-12-31 that says what is absent and where. Rows without a named check fall from 470 to 439. Of the 439, 174 are in
the release gate and 265 are deferred with a cause. The four state counts and the gate counts do not move.

Each group was read by a reviewer who had not written it, and what became of every finding is recorded below.

**The audit trail, read again.** Eight findings came back and every one held.

- [18.10.1-14] required a refusal-shaped outcome for all six events. Only two of the six are refusals; the
  other four are a change of generation, a restore, a key, and the state of Secure Boot. A system that meets
  the rule would have failed it, which is the worse of the two directions a check can be wrong in.
- [18.10.1-1] fixed the population at two postures where the rule says each posture, and read the rows
  against this section's own prose rather than against what the reference systems ship. A capability nobody
  here thought of was therefore the one thing the check could not see.
- [18.10.1-18] proved only the receiver's identity, and the rule says each side, so a one-way arrangement
  passed. It also turned sending on itself without reading the state before the owner acts.
- [18.10.1-12] demanded the signals a program handles and the files it opens, which that rule does not ask
  for, and looked for a denial without requiring enforce mode, so in complain mode a profile that allows
  everything passed.
- [18.10.1-5] said six events where the rule lists seven, the start of auditing and its stop being two.
- Four of the cells edit a trail, replace a trusted key, change the state of Secure Boot or add an account,
  and none said that the machine is one that can be thrown away. Each says so now.

What held: the six fields of [18.10.1-5] and its rule that a loaded rule is not evidence, the
tamper-resistance steps of [18.10.1-19], the held and since-when steps of [18.10.1-20] with its restore and
its negative control, and the three ways of logging in that [18.10.1-22] reads.

**The logs, the device groups and the rest of section 18, read again.** Two readings came back together, and
both found the same class of defect: a check whose population was whatever the tester happened to do.

- [18.2-12] read the report against itself. It now takes an independent list of every socket that accepts a
  connection, from the machine, and requires the two to agree one for one, so a report that agrees with itself
  and differs from the machine is caught.
- [18.3-23] required only that every entry carry a mark. Every patch could be called Saxum's own, and the
  obligation to offer it to its authors would never arise. The diff and the upstream source are read now, so
  the classification is the reading rather than the label.
- [18.4-2] tested three inputs. The rule says text the program did not make, so the inputs are listed before
  the test and a fourth one that exists fails the rule.
- [18.6-10] tested containment only. A range drawn round numbers that were already typed contains them and is
  not a range they came from, so the assignment is read first and the listing is read against it.
- [3.8-8] could not tell a figure computed from the current time and uptime, once, from one read out of the
  recorded boot event, because neither moves when the clock jumps. The figure is compared with the record.
- [3.8-11] read one line of each logger. A logger that writes the identifier on its first line only passed, so
  several lines are read, and again after a rotation.
- [25.9-5] let the tester choose which boot file to change. Every file the generation puts there is changed in
  turn now, so partial signature coverage cannot pass.
- [25.3-15] polled the group list, which cannot see an interval shorter than its period. The group is read from
  a record the device manager writes as it assigns it.
- Three cells asked for more than their rules do. [18.4-3] required a configuration file where the rule forbids
  a behavior, so a terminal whose own default refuses both would have failed. [25.3-14] required the addition
  and the grant to be logged, which that rule does not ask. [25.3-16] required a particular place, and the
  rule's words are "show all the time", which a line written once at the start does not meet either.
- Three more mutate a machine: they start a listener, stop a directory service, jump the clock, change a boot
  file and edit a chain. Each says now that it runs on a machine that can be thrown away.

One finding was declined. [18.10-38] was to be made to read the user guide for a case it does not cover. That
is [18.10-21]'s question, and the three behaviors of [18.10-38] are shown by a start; the cell now says that
it runs in the virtual machine of [18.10-34] and that the guide is not read here, so the two are not merged
into one reading that would answer neither rule.

## A page whose Sources covered a third of its own table

The survey of distributions without systemd tables nine of them and its Sources section named three. The source
line at the top of the page named the record for the rest, the notes kept with each virtual machine, so the page
was not wrong; a reader who went to Sources for the record of a row about KaOS or MX found three addresses and
nothing saying that the other rows were somewhere else.

It says now that the three were run here, that every other row comes from those notes, and that Void was not
looked at at all, which the page's closing paragraph already said. It also says what the addresses are not: they
are the projects' own and they are not the record of a row. No address was fetched for this, because a project's
home page does not support a claim about which login screen a distribution ships, and an address that cannot
carry the claim would be worse than the gap it filled.

**A third reading, of the corrected cells.** Fourteen of the thirty-one were rewritten again, and this round
found four more ways a broken system could pass.

- [3.8-17] flooded a logger without requiring the flood to exceed what the service keeps, so a logger that keeps
  only the newest lines never had to drop the beginning. The flood exceeds the kept bytes now, and the first
  cause line is identified by its own time rather than by having survived.
- [25.3-16] could be satisfied by the value printed once at the start, which is still on screen when it is read.
  Two samples are taken now, early and late.
- [25.9-4] said the swap must not be readable from a medium, which a machine with no tooling satisfies. The
  mapping that opens it is read instead.
- [3.8-14] is read at one boot for both cases, so a reader that names every message it sees fails as one that
  names none does.

Four were too strict, which fails a system that meets its rule. [3.8-2] required the socket to be absent, which
a conforming dependency prevents, so the socket-maker is stopped by hand on a machine that can be lost.
[18.10.1-22] required all three ways of logging in on every edition rather than the ways that edition offers.
[25.6-4] failed a declared interface that is mounted lazily. [18.10-1] and [18.10.1-1] were told apart properly:
they are two tables, the posture table of section 18.10 and the parity table of 18.10.1, and neither now stands
for the other.

Two findings were declined. [25.3-16] was to be moved off a real machine, and the rule compares a real machine
with a simulated one, so it is read where the rule puts it. [25.3-15] was said to name no instrument, and the
instrument is the device manager's own record of the assignment, which the cell now names.

**The third reading, and the last one this round is allowed.** Five findings held and all five were applied,
and they were the same two directions as before.

Three were too broad in what they demanded of a conforming system: [18.10-1] asked for every property that
differs between two postures where the rule says a security property; [3.8-2] asked for the dependency to
appear in the after list where the rule says the service depends on the one that opens the socket; [25.6-4]
left the population of interfaces to the reader's memory and now requires the search of the text and its hits
to be recorded.

Two were too narrow in what they checked: [25.3-13] opened one node of a receiver family where the rule covers
the family, and [25.3-16] took two samples, between which a value could be absent, where the rule says all the
time. Both now cover the whole population, and the second takes samples the run is not told about.

The same reading reported eight of the fourteen as not executable, because the declaration, the group, the
posture or the field they need does not exist in the tree. That is not a defect in a check: it is the rule
being not met, which the result column already says, and stage 5 allows a result that is not run when what
prevents it is named. What it does mean is that these are procedures for a system that will exist.

Three rounds is where this stops, and one thing is left for a reader to know. The wording of the five cells
above was written after the last read of them, so it carries findings applied and not read again. The class of
defect is known and named, and the next hand that touches these rows should look for it first: a population
fixed by the cell, and no demand beyond the words of the rule.

## Ten rules about the shape of the service graph

Section 23.2 asks things about the graph of services that no single file answers: no service depends on a masked
one, an essential service depends only on essential ones, each capability has exactly one provider, two services
that declare a conflict are not both present, each required role has exactly one holder, no service raises a
limit above its ceiling, and a service keeps at least as many recorded deaths as its restart policy counts.

Seven of the ten below now name the comparison between the declarations and the compiled database. The other
three are different instruments: [23.2-16] reads every shipped program with readelf for the libraries it names,
[23.8-6] is five refusals in a disposable virtual machine whose firmware holds the owner's key, and [24.2-1]
reads /proc/mounts for every btrfs subvolume, and reads it again after a remount and after a switch.

**One reading, and what became of it.** Seven findings, six of them held, in the two directions the earlier
batches taught us to expect. The first mattered most. Five of the ten told the reader to take the masked set, or
the capabilities, or the conflicts, or the roles, or the limits from the service declarations, and those
declarations carry no such field, so the population was empty in every build and each of the five would have
passed a system that breaks its rule. The cells now read the emitted service document that site/manifest.nix
builds, and where the field is absent they record the rule as not met, because a declaration that cannot
express the thing is the answer rather than an empty set to pass.

Two were too strict, and cost a system that keeps its rule. [23.2-9] read a service that counts no deaths and
keeps no record as not meeting its rule, where nothing required and nothing owed is the rule kept; the cell now
names max_death_tally and what its null means. [23.2-8] read a service that sets no limit as not meeting its
rule, which it does not, and the cell now asks for a ceiling only where a limit was set. [23.2-16] resolved a
soname against the program's own search path alone, which fails a library found through the loader's cache,
and its exception is now limited to a program the project does not build. [23.8-6] now says the machine it
refuses boots on can be thrown away.

One was declined. [23.2-4] and [23.2-6] were said to reduce to a single test, and they share a shape, but one
counts the providers of a capability and the other the holders of a role, and each needs its own field read.

The ten are not marked as run. Every one keeps the reading of 2026-12-30 or 2026-12-31 that says what is absent
and where, and the state column does not move.

## Nine rules about the desktop

Section 24.5 asks for things a person needs from a desktop and the editions do not offer: a way back to the
settings of the edition, a copy of an arrangement before a program replaces it, one file for the panel that can
be applied and handed on, one place that lists the keyboard shortcuts and shows a key two programs share, one
place that counts when two toolkits keep the same setting, one action that changes the theme everywhere,
settings that can be written out as text and applied on another machine, and no password inside what is written
out.

Nine cells now name those, and each is built around the negative case rather than the happy one, because in
every one of them the happy case is the easy half. [24.5-14] holds more than one unsaved document open while it
resets one part and then all of them. [24.5-15] restores from a virtual terminal with no desktop running,
because the change that made the desktop unusable is the case the rule is about, and then renames the kept copy
and restores again, since a restore that succeeds without its copy never read it. [24.5-16] applies each panel
file on a second machine, takes it back, and then hands that machine one naming a widget the edition does not
install, so a refusal that names the widget is what is tested, rather than an acceptance that proves nothing.
[24.5-20] hands the reader a KDE panel script that sets an entry, writes a key outside the panel and starts a
program, and requires two of the three to be left out and named, and what was stored to be data.

Three of the nine reach for a population a hand-kept list would get wrong. [24.5-17] takes the shortcuts from
the settings files of the programs themselves, the KDE shortcut file and the XFCE channel. [24.5-18] takes the
settings both toolkits keep, from whichever source the system declares and checked against their own files, so an
undeclared shared setting is caught. [24.5-21] takes the programs from the edition's own declarations, with the
window decoration and the panel named separately, and reads each twice: after the action with nothing restarted,
and then after a restart.

The last two are a pair. [24.5-19] writes the settings out and applies them on a second machine, and checks the
claim the text makes against the settings files of the edition, so a text carrying three settings and claiming
three is not taken for the whole desktop. [24.5-22] puts a known test value, and never a real secret, into each
place the edition's settings files and keyring descriptors name, writes the settings out, and searches the text
for each value; the program that needs each left-out value must be named.

**One reading, eighteen findings, all applied.** They fell into the classes the earlier batches had already
named, and the largest was again the instrument. Six cells told the reader to run something that does not exist:
a command that returns the desktop to its edition, a command that restores an arrangement, a facility that
exports settings and applies them, a reader for a panel arrangement, and the program whose refusal names a
missing widget. Each of those now opens by saying that a system offering none does not meet the rule and that
there is nothing to run, so the cell answers today as well as describing what to do when the thing is built.
That is the same treatment five rules of section 23.2 got in the batch before, and it is the honest form: a
check for an unmet rule either produces the finding or it pretends.

Three findings went the other way, and cost a system that keeps its rule. Two cells required the copy of a
replaced setting to be at a path the program prints, where the rule says only that the copy is kept; the copy
must now be findable, by whatever means, and the printing is gone. [24.5-17] required the list of shortcuts to be
built from the programs' own settings files, and [24.5-18] required the shared settings to be found key by key,
where neither rule says how a system may build its list; both now test completeness and let the construction
alone.

Three populations were left to the tester and are now taken from the edition's own declarations: the places
that hold a secret, the panel files a desktop writes, and the programs that follow a theme. One cell passed a
system that breaks its rule by checking one unsaved document where the rule says a document, and one passed a
restore that regenerated what it had never read; the first now opens every document and the second renames the
copy. Two changed a machine without saying it could be lost, and now say so.

None of the nine is marked as run. Rows without a named check fall from 429 to 420, and the share of them that
stands in the release gate falls from 164 to 155, the rest being deferred with a cause.

## Seven rules about limits on an account

Section 18.12 is the one place the specification allows a limit on what a
person may do, and it surrounds the limit with restrictions: the person whose
account it is must see it in plain words with who set it and since when, the
setter must not learn what the person does, a limit that ends a session must
warn five minutes ahead and let the person save, no file of the account may
change when a limit is set or removed, only the privilege of section 18.6 may
set one, and the system must say what a limit does not prevent.

No edition has any of this. The one program that would offer it is refused at
evaluation, at site/base/parts/no-systemd.nix:75, because it asks for the age
of a child, which [18.12-8] forbids, so the seven cells are procedures for a
system that will have limits. Each opens by recording that a system offering
none does not meet its rule, which is the treatment the absence classes got in
the two batches before this, and each then says what to do when the thing
exists.

The cells are built so that the easy passing answer is not available. [18.12-1]
takes the limits from the place the tool writes rather than from the screen,
and has a second administrator set one more, so the author and the date are
exercised rather than a single label being read. [18.12-2] acts under the
account in three distinctive ways, a file whose name is unique, a program whose
name is unique and a unique string written into a file, and then reads
everything the setter can see: none of the three may appear, and the counted
time is the one thing allowed across.

[18.12-3] reads the clock of the machine against the time the warning names, so
a warning at the wrong moment is caught, and it carries the other case too: a
limit that ends no session must warn nobody. [18.12-4] records every file of
the account five ways, its name, contents, mode, owner and modification time,
once with the account logged in and once with it out, because a tool that
tidies a session can touch a file either way.

[18.12-5] attempts to set, change and remove a limit without the privilege,
through every interface the generation ships rather than a list kept by hand,
and then grants the privilege to a second account and requires that account to
succeed, which is what tells a refusal of privilege from the absence of a
feature. [18.12-6] tests the case the rule itself names, another system started
from a stick, rather than a principle. [18.12-12] tests each of the three
things a limit permits by what it permits, and requires a limit set by an age
rating alone to be refused or shown as derived, since the rule says a rating
describes a program.

A reading of the seven, made against each rule's own words, found a dozen
places to change and all were applied. Two cells demanded more than their rule:
[18.12-2] required the counted time to be shown although the rule makes the
count optional, and [18.12-3] required the warning in a particular place and to
name a time, where the rule fixes five minutes and says nothing of either. Two
would have passed a system that breaks its rule: [18.12-2] looked only for the
names of the three actions, so a setter told that three programs ran passed,
and [18.12-4] compared the attributes of the files it found, so a file the
limit added to the account passed. Two instructed a change to a machine without
saying the machine could be discarded, the second administrator of [18.12-1]
and the privilege granted in [18.12-5]. [18.12-6] demanded the stick be named
where the rule says such as, and now asks that the statement cover the boot the
test performs. [18.12-12] asserted that an end day is not required without
testing it, and now sets a limit with none. [18.12-5] and [18.12-12] gain the
sentence that says what to record where no limit exists, which the other five
already carried.

None of the seven is marked as run. Rows without a named check fall from 420 to
413, and the share of them that stands in the release gate falls from 155 to
148, the rest being deferred with a cause.

## Nine rules about notices, the clipboard, recordings and ports

Section 18.2 is where the specification deals with the surfaces that can leak
what a person does: a locked screen that repeats what a notification said, a
clipboard history that keeps what a password store marked secret, a recording
nobody on the machine can see, a port that gives access to memory, and a device
that appears while the screen is locked. Nine rules, and no edition meets any
of them.

Each cell opens by recording that the tree does not do the thing, and then says
what to do when it does, the treatment the absence classes have had since the
batch on the desktop rules. The programs are taken from the package list rather
than assumed, since a check that names a notifier the edition does not ship
cannot be carried out: xfce4-notifyd at site/base/parts/xfce.nix:226 and
xfce4-clipman-plugin at site/base/parts/xfce.nix:242 are the two the XFCE
edition carries, and the KDE edition's own are named as such.

[18.2-22] is the most cited row left without a check, six other rules relying
on it, and its cell covers all four of its clauses: the question before a
device connects, no question where the kernel says the IOMMU protects the port,
a new device that waits while the screen is locked in either case, and the
deployment option that demands the question on every machine. [18.2-20] is
built around the lock state, with the device that was in use before as its
control, since a cell that only shows a new device refused passes a system that
breaks every device on a lock. [18.2-18] refuses the recording as well as
allowing it, because a portal that asks and then captures anyway is the failure
the rule is written against.

Three of the nine were changed after being read against their rules. [18.2-14]
now says that an edition keeping no clipboard history meets its rule, so a
system is not failed for having nothing to keep. [18.2-19] now requires the
program marked to be one that knows nothing of marking, such as a terminal,
where the draft took whichever program came first and would have passed a
system that only marks programs built to cooperate. [18.2-24] now separates the
SHOULD from the MUST: a program that does not mark its own window is not a
failure of the rule, and the surface that shows and lifts a mark is.

None of the nine is marked as run. Rows without a named check fall from 413 to
404, and the share of them that stands in the release gate falls from 148 to
139.

## Seven rules the document leans on, which named no check

Rows without a named check fall from 404 to 397, and the share of them that
stands in the release gate from 139 to 132. The seven are the ones other rules
cite most and that named no check: [20.4-5] and [20.4-6] at five citations
each, [25.9-7] at five, and [25.9-10], [18.11-1], [7.1-4] and [19.7-16] at
four. A rule that other rules rest on is worth a check before one that nothing
refers to, which is how this order was chosen rather than by section.

Each cell opens with what the tree does today, per the absence classes, and
then gives the procedure for the system that does not exist yet. [20.4-5] is
the one that is half here: site/status.nix reads every file of
/sys/devices/system/cpu/vulnerabilities/ and the microcode line of
/proc/cpuinfo, and the report of 18.10 that has to carry the same values does
not exist. Its check compares the report against the kernel's own set of files
rather than against itself, so a flaw the kernel names and the report omits
fails.

[20.4-6] hands the program two bad files rather than one, an unsigned one and
one whose signature is altered while its checksum still matches, because a
checksum alone lets the second through. [25.9-10] takes each of the four
actions the rule names and starts each of the three starts after it, then
breaks the measurement on purpose and requires the passphrase and the screen to
say why, then picks a boot entry no action prepared as the control. [25.9-7]
has no subject yet, since no edition ships a disk that opens without a
passphrase, and the cell says so before naming the three shells it would
forbid.

[18.11-1] builds its population from what the machine actually sends, read from
another machine on the segment rather than from the settings of the programs
that send it, and allows the two kinds the rule allows: a request for the time
and a request for a package. [7.1-4] names two items that fail with the
component installed, the hardware encoder of OBS Studio and gamemode asking
through systemd's path at site/base/default.nix:271. [19.7-16] requires the
rollback menu not to claim it warned anybody, since that menu cannot.

None of the seven is marked as run, and the state of every one stays not met.

## Section 14, the release record and the tests of a screen

Rows without a named check fall from 397 to 369, and the share of them that
stands in the release gate from 132 to 104. Section 14 is the first section
closed: it had 28 gate rows without a check and has none.

Four of the eighteen cells were corrected before they were committed, and the
correction is the part worth keeping. The drafts said no figure of section 14
is measured anywhere. It is: reference/xfce-and-plasma-measured.md measures the
memory in use after a login and the time from the login to a visible clock, for
both editions, with the instrument each reading came from and the days they
were taken. The same page measures in two virtual machines, so [14-14], which
says a virtual machine does not count for a criterion about hardware, is not a
rule about an empty set: the readings exist and are of the kind the rule
refuses. Both cells now say what the page holds before saying what it does not.

That is the third batch in a row where a cell claimed an absence the tree
contradicts, and the cause is the same each time: a search for the words of a
rule finds nothing, and the thing is present under other words. The memory of
two desktops is measured under "what each desktop costs" and never uses the
word memory of the rule's sense. [14-2] demanded the same machine and method as
the release before, which the rule does not require; it now requires the record
to say when they differ.

The rest of the section splits three ways. Eight cells are about a figure and
the record: the minimum machine of [14-16], input latency, the fixed set of
work, the limits set before the second release. Seven are about how a screen is
tested, and each keeps the three outcomes apart, so that a picture that is old,
missing, or uncertain is reported as not tested and never as passed. Three are
about a release being a thing other people can check: the record is signed on a
machine that does not hold the key, its machine is listed with its firmware,
and the signing machine is not the one tested.

Two cells record what the tree holds. reference/specification-comparison.md
takes its statements about Saxum Linux from the rules and has a section of
sources, and gives one date for the reading of all of them rather than the date
each was read, and says nothing of what remains if the person who maintains the
project stops. No user guide exists, so nothing calls any part of the system an
emergency stop, and nothing says where a stop is either.

None of the eighteen is marked as run, and the state of every one stays not
met.

## The editions, and a checker that was reading the wrong tree

Rows without a named check fall from 369 to 358, and the share of them that
stands in the release gate from 104 to 93. Section 2.1 is the second section
closed: it had 11 gate rows without a check and has none.

The batch found a defect in the checker rather than in the register. Two cells
name reviews/games.md and reviews/local-ai.md, and the form checks refused both
as "in neither tree" while both pages sit in this repository. The path check
resolved a name against the tree it was handed and the implementation, and the
tree it was handed is the other repository, which links the document, the
register and the gate: so every check about their CONTENT read the right bytes
while a page that lives only here read as absent. Measured: of every path the
register names, 397 resolve in the implementation tree, 7 here and in the other
repository together, and 2 here alone.

The first repair moved that single root, and it was wrong twice over. It
stopped searching the tree the checker was handed, so a name that resolves
there would have been refused, and it hid the shape of the fault, which is that
the check knew two trees and the project has three. The check now searches all
three, and an arm holds both directions, one page that lives here and one that
lives nowhere.

That defect is worth the note for its other direction. It reported a file that
exists as missing, which is loud. Had the other repository gained a stale copy
of a directory this one also has, the same code would have accepted a page that
no longer exists, and nothing would have said so.

The eleven cells themselves: two are about the bus and its supervisor. [2.1-6]
is half a gate already, since scripts/test-bus-activation.sh refuses a BUILT
system in which a package of the merged profile ships an activation file for a
name a supervised daemon owns, and takes its declared set by grepping the
noBusActivation call sites rather than keeping a second list. [2.1-7] and
[2.1-8] have nothing, and the tree says so itself at
site/base/default.nix:6526-6533, a DEFER whose route would be fifteen declared
nodes and an s6-sudod service, evaluated 2026-08-11 as not fired.

Four cells are about a program a person uses: the settings page at site/kcm.nix
and the applet at site/plasmoid.nix are graphical programs of this project, and
nothing compares either with the guidelines of the desktop it is made for,
reaches it with the keyboard, reads it with a screen reader, or shows its state
without color. The screen reader half of [2.1-16] cannot be tried until
[2.1-22] is met, which reviews/local-ai.md:152 records.

[2.1-23] needed a search for its own words to be read before it could be
written: the only two places the tree says fuzz are git apply's fuzz in
scripts/lint-patch-hunks.py:9 and a kernel struct field in scripts/hardware-
quirks.c:123, and neither fuzzes anything of ours.

None of the eleven is marked as run, and the state of every one stays not met.

## The path check learns a third tree, and a repair that would have been worse

The first repair of the path check moved the root the checker hands it, and a
review of the committed change named the fault in it before the batch was
pushed: switching the single root fixes the symptom, a page of this repository
read as in neither tree, and silently stops searching the tree the checker
actually holds, so a name that resolves there would have been refused next. The
same edit also hides the shape of the fault, which was never that the root was
wrong but that the check knew two trees while the project has three.

The check searches three trees now: the caller's, this one, and the
implementation. A page that lives only here is found, and a page that lives
nowhere is still reported, and the selftest holds both directions because
either alone passes on the old code. The earlier root switch was reverted in
the same commit that landed the real fix, and the other repository's own
account of it was corrected, which is the direction the record travels when a
repair is replaced rather than extended.

The public guard caught the first draft of this entry naming the checker, which
is one of the names the register's rules keep out of the published tree. The
entry now says what the repair did and which trees it reads, which is the part
a reader of the public repository can check.

## The reproducible build, and two programs whose names invert the rule

Rows without a named check fall from 358 to 347, and the share of them that
stands in the release gate from 93 to 82. Section 18.3 is the third section
closed: it had 11 gate rows without a check and has none.

This batch was searched before it was written, and the search produced the
opposite of an absence twice. scripts/refuse-duplicate-builds.py reads as the
program that would record two builds, and its subject is inverted: it REFUSES a
round that builds one thing twice for one architecture, as waste, and holds a
baseline of duplicated builds. scripts/check-toolchain-rebuild.sh reads as the
program that would build the compiler twice, and it answers whether the next
round has a compiler rebuild queued, and prices the hours. Both cells name the
program and say what it does instead, because a reader who searches for the
rule's words finds these two and would otherwise take one of them for the
check.

The rest of the section is a set of things that exist as mechanism and have
never been exercised. The sandbox is pinned at site/base/default.nix:6601-6602
as sandbox = true with sandbox-fallback = false, and scripts/lint-bare-nix.py
refuses the bare command that reverts in silence. The PKGBUILD-derived kernel
is fetched as a tarball with a hash at site/kernel-cachyos.json, so nothing of
the PKGBUILD runs. nix-ninja is a flake input by revision at flake.nix:82 and
stands in flake.lock. The Nix that builds the system is patched in
patches/nix/build-daemon/, moved onto each revision by scripts/rebase-nix-
patches.sh, and nixpkgs is patched at flake.nix:112.

So the cells are about verification rather than existence: build twice and
compare output hashes, keep one record of which of the four states each package
is in, name in the release notes every component built once of the eight, keep
the key beside every source whose signature is checked, and keep the build
tools in the published sources at the revision the release was built from.

One cell is a count that happens to come out right today and is still not met.
Exactly two sources have their signature checked, Brave and Ladybird, verified
in scripts/browser.sh, and exactly two keys are kept, site/base/keys/brave.asc
and ladybird.asc. What the rule needs is the join between those two sets, which
nothing makes: a third verified source could be added with its key fetched from
the same place it came from.

None of the eleven is marked as run, and the state of every one stays not met.

## The console, and a generation that records the mechanism instead of the sink

Rows without a named check fall from 347 to 337, and the share of them that
stands in the release gate from 82 to 72. Section 6.5 is the fourth section
closed: it had 10 gate rows without a check and has none.

One cell records an inversion rather than an absence, which is the sharper
finding of the batch. [6.5-7] asks the generation to record where a service's
output ends up, and says in the rule's own words that it must record the sink
reached and not the mechanism used. The tree records exactly the mechanism:
site/modules/service-expectations.nix gives every service a logs_to with five
values, own-logger, syslog, nothing, on-demand and errors-only, each with its
reason and measurement, and the path is computed at build time by
site/base/parts/var-logger.nix as /var/log/<name>/ and never written into
site/manifest.nix. So the record exists and answers a different question from
the one a person reading a generation needs to answer.

[6.5-8] and [6.5-9] are satisfied by that same construction and by nothing
else. Every system service's sink is /var/log/<name>/, which is absolute,
outside world-writable space and outside every home; the services of each
person write to /var/log/user-tree/NUMBER. Both rules want the reading rather
than the construction, so both cells ask for a program that takes every sink
the generation and the running machine have and tests it, because a path
assembled from a service name is text a person can change.

Two cells record what the machine decides rather than what a person chooses.
The console font is free of the kernel's own limitation, being pkgs.kbd's
LatGrkCyr-8x16 with Latin, Greek and Cyrillic at
site/base/default.nix:6697-6701, and its size follows showconsolefont -i: a
screen with small dots gets the double size. That is the hardware choosing, and
[6.5-14] puts the choice in a person's hands. The font script does keep a
console usable when one refuses, which is [6.5-11] half answered, though
nothing tests a refusal.

Nothing prints before a login at all: agetty stands in the tree only as util-
linux's program at site/base/parts/utmps.nix:89, and no file sets a banner. The
rule is read when something is broken, so the check requires the banner to be
readable on a machine whose desktop does not start.

None of the ten is marked as run, and the state of every one stays not met.

## Secure Boot, where seven rows already carried a reading and no check

Rows without a named check fall from 337 to 330, and the share of them that
stands in the release gate from 72 to 65. Section 18.10 had 7 gate rows without
a check and has none.

This batch was unlike the last four. Each of the seven rows already carried a
dated reading in its result, written on 2026-12-30 and 2026-12-31, so the
question was never whether the thing exists and always what a person would do
to look. Nothing in those readings needed correcting, which is worth saying
after three batches where a search for a rule's words found the thing under
other words: these seven were read from the tree and stand.

The readings and the checks had to agree, so a few checks are shaped by what
the reading found rather than by the rule alone. [18.10-3] is the clearest. The
rule itself says the refusal is checked on the running system, because the
service that opens the shell is not in the compiled database of section 9, and
the reading found no file in site/ naming emergency, rescue, sulogin or a
console shell. So the check cannot be a reading of a build at all: it names
each way to a shell that needs no service and requires a deployment to declare
a refusal, applied and then tried on the machine.

Four of the seven are about a firmware nobody has signed anything for. There is
no program that adds a key, keeps the maker's keys or lists Microsoft's; no
report says an older signed bootloader can still start what its own menu names;
no menu of the bootloader at site/tags/is-bootloader-limine.nix is signed; and
no repair medium exists to sign. Each cell therefore records the absence and
then gives the procedure for the machine that has Secure Boot, including the
two readings a person cannot guess at: whether the firmware will be in force
after the next start rather than being in force now, and which maker keys were
present before an owner's key was added.

[18.10-24] and [18.10-28] are the two where the rule's reason decides the shape
of the check. A change that leaves one maker key out fails even when the
machine still starts, because the graphics card or the laptop signed with it
stops at its next update, and a repair medium that needs Secure Boot off cannot
repair the machine whose firmware will not start what it is meant to repair.

None of the seven is marked as run, and the state of every one stays not met.

## The activation, where the tree adds one hook and no comparison

Rows without a named check fall from 330 to 324, and the share of them that
stands in the release gate from 65 to 59. Section 0.8 had 6 gate rows without a
check and has none.

Every one of the six already carried a dated reading, so the batch was writing
procedures for findings that were made and not re-making them. The readings
share one cause and it is worth stating plainly because five cells rest on it:
the tree overrides no part of an activation except the pre-activate hook at
site/base/default.nix:7532, so the disturbed set, the comparison with what was
restarted, the treatment of a service that mounts, and the report of
configuration that changed alone are all SixOS's, and this project adds to none
of them. The restart radius that scripts/vm-deploy.sh computes at line 113 is a
deploy tool's for a test machine, which is the half a reader finds first and
would mistake for the activation.

[0.8-16] is the one with something to build on, and its cell says what already
holds. The pre-activate hook parses the incoming doas.conf with the doas that
still works, because /etc/doas.conf is a symlink into the new generation and
the doas that doas.previous restores reads that same file; one syntax error
would leave nobody able to become root on hardware. scripts/test-doas-conf.sh
holds the readings that check rests on, which is the shape this project wants:
a test that fails here rather than on a real machine. What the rule adds and
nothing tries is the case across three activations, reading doas.previous after
each, and the first boot where CURRENT_SYSTEM does not exist.

Two cells are shaped by a reason the rule gives and a check could easily
contradict. [0.8-13] asks for a report of configuration changed with no service
changed and forbids nothing else, so its check requires the line and requires
that nothing be restarted on the strength of it; a check that restarted the
daemon would fail the rule it was written for. [0.8-12] keeps a mounting
service out of the restart set and still wants the count of mounts that wait,
so leaving the mounts alone silently fails it.

None of the six is marked as run, and the state of every one stays not met.

## Section 25, where every row already carried a reading

Rows without a named check fall from 324 to 313, and the share of them that
stands in the release gate from 59 to 48. Eleven rows across section 25 and its
subsections, and every one already carried a dated reading, so the batch wrote
procedures for findings that had been made.

Four of the eleven have no subject yet and say so before giving the procedure,
which is the treatment the register settled on for a feature that does not
exist: no edition sets an encrypted disk, so the passphrase question, the
recovery key and the two rules about a security chip describe a machine that
has not been built. The reading beside the installer is the one worth keeping
in view, because it says what would be wrong once encryption lands: the
question is on the serial port only and in the US layout.

Two cells are about a list rather than a machine. [25.2-3] asks for the setup
that systemd's init does itself to be enumerated, and docs/without-systemd.md
gives a row to every part systemd ships while having no section for the setup
before any unit runs, so the page is nearly the artifact the rule wants and the
missing section is the rule. [25.15-5] asks for an order over the services that
need confinement, and nothing marks a service by what it takes from outside, so
the order has no input.

[25.6-1] is the sharpest of the eleven because its counterexample is already
recorded one rule away: nothing sets the owner and mode of /run/lock, which the
component it replaced did. The rule is general over every row of the page, and
the reading beside it names the single instance found. Its check therefore does
both, the general reading of each row against what its component did, and the
particular one that a machine can show.

Two cells had to be written so that the check does not contradict the rule.
[25.4-5] fails an option left to its default even when the default is right
today, because the rule says set and not correct. [25.7-7] allows a satellite
receiver to be the only source on a machine declared without a network, and its
check keeps that exception rather than counting the receiver as one source
among several.

None of the eleven is marked as run, and the state of every one stays not met.

## The desktop session, and a gate whose population is the wrappers

Rows without a named check fall from 313 to 301, and the share of them that
stands in the release gate from 48 to 36. Twelve rows across 3, 3.1, 3.7, 6.2.1
and 6.2.3, every one of which already carried a dated reading.

The batch found a defect in a gate, which is why [6.2.3-4] took two reads
rather than one. The reading records that the exclusion of supervised names
from bus activation is applied by hand to three packages and that the
intersection is computed at runtime. There is also a build-time gate,
scripts/test-bus-activation.sh, and its declared set is built by grepping the
noBusActivation call sites in site/base/default.nix. That makes the population
the wrappers rather than the supervised service database, so a supervised
daemon nobody wrapped is in neither set: absent from the declared names and
present in the profile, which is exactly the pair the rule forbids. A gate
whose population is the thing being checked is the shape this register has
recorded before, and the cell now says so and asks for the set to come from the
service database.

Two cells are about a decision that has not been made rather than an artifact
that is missing. The standalone X server is not in the tree at all, the DEFER
for its vendoring was evaluated and found not fired, and the decision the rule
above it rests on, which edition offers the X11 session, is recorded as not
made. So [3.1-12] and [3.1-10] describe a machine that cannot exist until
somebody decides, and the cells say that rather than pretending the absence is
a task.

[6.2.1-9] is the rare rule that forbids something the tree does deliberately
and explains why the distinction matters: a program may be started by a store
path, and a directory may not be put in a variable. The sessions do put store
bin directories into PATH and set LD_PRELOAD to a store library, so the repair
is in the variables and not in the paths.

None of the twelve is marked as run, and the state of every one stays not met.

## The status report, and a policy that is declared but not granted

Rows without a named check fall from 301 to 291, and the share of them that
stands in the release gate from 36 to 26. Ten rows across 9, 9.1, 9.2, 19.7 and
19.10, each of which already carried a dated reading.

[9-11] records the sharpest shape in this batch: a permission policy that
exists and does not reach the grant. The three permissions are declared per
service in svpermsPolicyFor, with a status default of public, a control default
of owner and events null, and the five services a desktop manages given the
group svctl. The step that applies them takes only the names and passes -o for
every service and -O svctl -E svctl for the named ones, so two of the three
values are fixed in a shell command and the declaration is a comment on them.
The tree says so itself at site/base/default.nix:6288, where a note observes
that a changed value would alter what the report expects and not what is
granted. A declaration that a later reader would take for the policy is the
shape worth naming, because the report and the grant then agree with each other
and not with the declaration.

Three cells in section 19.10 rest on one fact and are stronger for it: BUILD_ID
is the constant rolling, written for every build, so a generation cannot name
the revision it came from, a list of generations cannot distinguish two, and
two generations cannot be compared. The third of those is a rule about showing
what differs, and its check asks for the comparison to come from the two
closures and to show a version that changed as changed rather than as a removal
beside an addition.

Three cells are about a report that answers less than it appears to. The status
report carries supervised and supervised_undefined and none of the fields the
section names, so a service can be missing from it entirely; the manifest
carries no enablement, provides or role, so it describes what exists rather
than what each service is for; and nothing compares a session's entries with
what the generation declared, so an entry a person did not install runs their
session unreported.

None of the ten is marked as run, and the state of every one stays not met.

## Paired tests, timers, and an edition with no portal backend

Rows without a named check fall from 291 to 281, and the share of them that
stands in the release gate from 26 to 16. Ten rows across 6.6, 7.1, 18.1, 21.3
and 21.7, each of which already carried a dated reading.

[18.1-1] is the clearest statement in the register of a check that cannot fail,
which is why its cell gives the shape rather than the finding. The refusal half
exists and is thorough: scripts/test-release-images.py makes the attack three
times, with an image changed after it was signed, a signature from the wrong
key, and a signature made for another purpose, and each is refused. What
decides whether that shows anything is missing, because a check that refuses
everything passes the first half and proves nothing. So the cell asks for a
pair of runs per row and for the off run to produce the file the on run
refused, which is the only reading that separates a working check from an inert
one.

[7.1-2] is the one row where an edition is right and the reason is written
where a reader will find it. XFCE ships xdg-desktop-portal-luminous with a
configuration that names it for Screenshot and ScreenCast, and the file records
why gtk cannot serve either. The KDE edition has no backend of its own at all,
so a Plasma ScreenCast request reaches only gtk, which does not implement it,
and capture fails with nothing saying why. Nothing has yet captured a frame on
either edition, so the cell asks for both the configuration and a recorded
file.

[21.7-1] found a defect that a search for the rule's words would have missed,
because the tree does not say poll anywhere: the settings page and the applet
carry timers of 2 and 15 seconds and subscribe to nothing, while both the
supervisor and the message bus can tell them a service changed. The cell's
check therefore requires the subscription and requires the screen to say it is
out of date when the subscription drops, rather than to fall back to a timer.

Two cells had to keep a rule's own limit. [18.1-3] asks what held without a
protection, so a row whose protection turns out to do nothing fails it rather
than passing quietly. [21.7-4] makes the file index an addition, so a search
that stops working with the index off fails the rule the index was meant to
help.

None of the ten is marked as run, and the state of every one stays not met.

## The last sixteen, and the gate closed

Rows without a named check fall from 281 to 265, and every one of the 265 is
deferred: the release gate has no row without a check. It had 139 when this
context began, and the register carried 404 rows without one.

That is the whole of stage 5's population. A gate row without a check was the
defect the roadmap named as the thing that held the specification back, because
a rule nobody can test is a rule nobody can claim, and the count had gone down
a few rows at a time for weeks. Twelve batches in this context moved 129 rules
from none to a named check, and the last sixteen are worth a note of their own
because they are the ones that had no section to borrow a shape from.

Three of the sixteen already have their instrument and fail it. scripts/test-
closure-purity.sh fails on a build tool in a closure and prints the path that
holds it, and scripts/release-gate.sh runs it for each edition and image; the
last built server still carries a compiler, a linker and an assembler. The
cells say so rather than describing a check to be written, and their second
half is what a check needs to be worth running: the holding path, and the
exception an edition declares where it offers a compiler to a person.

Four more record the same defect from four sides, which is why they were done
together. The restart policy reaches one program rather than every service; no
failure is passed to a wider scope and no scope exists to pass one to; a
service declares how it is stopped and not what happens when it fails for good;
and the two properties the build layer accepts are never written into a service
directory. That is one shape, a declaration the build reads and does not act
on, and the four cells each name the place where it would have to become an
artifact.

Two cells are about a name that means nothing. Four of the ten settings the
table names are not tags at all, and of the tags that exist only one is read by
a service. The rule asks a setting to name something this system builds and to
be read by the build, which is the smallest possible requirement and is the one
the table does not meet.

None of the sixteen is marked as run, and the state of every one stays not met.
What has changed is not the state of the system but whether a reader can tell
what would settle each rule.
