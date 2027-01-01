# Contributing

You can help without writing code. The most useful thing is an error in the text, or a rule that cannot be
met.

One person, James Manring, reads what arrives and decides what goes into the text, with a reason. An answer can
take a while. No time is promised.

## Report an error

Open an issue and name:

- the number of the rule, such as [9.1-2], or the section
- the words that are wrong
- how you know: a command with its output, or a source with the date on which you read it

"I think this is wrong, and I could not find out" is welcome too.

A flaw that puts people at risk is no subject for a public issue. [`SECURITY.md`](SECURITY.md) says where it goes.

## Propose an idea

New ideas are welcome at any time, whatever the state of the document. Say:

- what a person could do afterward that they cannot do now
- what the specification says today, or that it says nothing
- the first step, and how one would see that it worked
- what speaks against it

Look in [`reviews/`](reviews/README.md) first. The idea may be there already, with what the editor thinks of it, and a
rebuttal is as welcome as a new idea.

An idea is not turned down for being unusual. When one is, the specification names the reason, under
"Not chosen" or in the answer to the issue. With something new to say, you can bring it up again.

## Change the text

1. Look in [`SECTIONS.md`](SECTIONS.md) for the section that owns the subject. Each fact is in one place, and
   every other place points there.
2. Write a rule as one requirement that somebody can check, with MUST, MUST NOT, SHOULD, or MAY in capitals.
   The reason stands beside it and is no rule.
3. Do not type a number. `python3 scripts/docform.py --number` gives one to each new rule.
4. If the system does not do it yet, add a paragraph under the rule: `Not met ([9.1-2]): what is missing.`
   Here 9.1-2 is the rule's own number, and the sentence after the colon says what the system does not do.
   Then give the rule a row of its own in [`rule_gate.tsv`](rule_gate.tsv): the rule, whether the first release
   waits for it, the act that clears it, and the line of the paragraph that says so. `--register` moves that
   line and never adds the row, and the checker refuses a not-met rule that stands in no act.
5. Write what is true now, and not what it was before. Plain words, American spelling. A line in the
   specification ends at 79 columns, and a line in a page around it at 120, unless the line holds a link
   that cannot be broken, or is a row of a table, which is read by column.
6. Run these six. The first two write a list again, and the fifth writes the page and the book into
   `build/`. The other three check, and each has to end without a finding:

```sh
python3 scripts/docform.py --terms       # writes the list of terms again
python3 scripts/docform.py --register    # writes rule_register.tsv again
python3 scripts/docform.py               # the form, the gate, and cited commits
python3 scripts/docform.py --selftest    # the checker still catches a fault
python3 scripts/publish.py --pdf         # the page and the book, every reference
python3 scripts/publish.py --selftest    # the publisher still catches a fault
```

The three checks each print one line, and these are what a clean run looks like: `docform: clean`, which then gives the
number of rules and of terms it counted (a count that moves whenever a rule is added, so it is not written down here);
`docform: selftest passed`; and `publish: selftest passed`. A run that finds something prints one line for each finding,
beginning with the name of the check, such as `RULENUM`, `GATE`, `REGISTER` or `ROADMAP`, and exits 1.

A result in the register begins with `passed` or with `part`, and cites a
commit of at least seven characters, of the history that is published.

A rule keeps its number when only its words change. When it asks for something else, the old number is retired
in Appendix D, and the new rule gets a new one.

## The assistance of AI tools

This project is made with the assistance of AI tools, and a contribution may be too. Say that you used them, if you are
asked.
A commit message is about the change, and names no tools. The same holds for such a contribution as for any
other: a source for each claim, nothing from memory that could be looked up, and somebody who has read it and
stands behind it.

## License

You keep the copyright to what you contribute. You offer code under MPL-2.0, and text and figures under CC BY-SA 4.0 and
under MPL-2.0 as well. The second license for text lets a sentence of yours move into the programs of Saxum Linux, which
are
under MPL-2.0. [`LICENSING.md`](LICENSING.md) says what each license covers.

Send only what you may pass on. Where you took over text or code of somebody else, name its origin and its license. It
keeps
that license, and the text says so at that place.
