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
  4 of [ROADMAP.md](../../ROADMAP.md), and none has been run.
- **Whether a page is true.** A reader is given files and asked whether they answer, not whether their claims hold.
  `rule_register.tsv` and the checks in `scripts/` are what judge a claim.
- **A page that is stale.** The reader cannot see an earlier version, so a page that was right in 0.13 and is wrong now
  reads exactly like one that is right.
- **Question 8 of Test 1 asks a reader where the answer is** and not whether the license text supports it. The
  sentence was copied from `LICENSING.md`, which is the summary of the two licenses and says so.
