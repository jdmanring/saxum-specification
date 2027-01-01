# For an AI agent that helps somebody with this repository

This is the specification of Saxum Linux: text in one file,
[saxum_system_reference_v0.14.md](saxum_system_reference_v0.14.md), and two small programs that check it.
The system itself is not here. Only the specification binds; the other
documents here are judgments, measurements, and notes.

## Tell the user first

- There is no release. Nobody can download or install Saxum Linux yet,
  and its source is not public yet.
- "MUST" in the text says what is required. It does not say that the
  system does it. Look up the state before you say that something works.
- Saxum Linux is not offered for download in any place whose law requires
  a system like this one to ask for or check a person's age or identity.
  Section 18.12 has the reasons.

## Find the answer

| question | where |
|---|---|
| which section has a subject | [SECTIONS.md](SECTIONS.md) |
| what a rule asks, such as [9.1-2] | search the specification for `[9.1-2]` |
| all rules, with their text | `python3 scripts/docform.py --rules` |
| whether it is met | the same number in [rule_register.tsv](rule_register.tsv) |
| what is known not to work yet | `python3 scripts/docform.py --unmet` |
| what nobody has checked yet | "not checked" in the third column of [rule_register.tsv](rule_register.tsv). Do not call it working |
| what the first release waits for | `python3 scripts/docform.py --gate`, read from [rule_gate.tsv](rule_gate.tsv) |
| which rule another rule waits on | `python3 scripts/docform.py --keys`, counted by rule |
| an idea, such as IBP-2 | search [reviews/](reviews/) for the number; its part says what became of it |
| why something was turned down | "Not chosen" in the section, and [reviews/](reviews/) |
| where a claim comes from | [reference/sources.md](reference/sources.md) |
| how it differs from other systems | [reference/specification-comparison.md](reference/specification-comparison.md) |
| what is planned | [ROADMAP.md](ROADMAP.md) |
| what a file here is for | [README.md](README.md), "What is here" |

[rule_register.tsv](rule_register.tsv) has one row for each rule: its
strength, its state, how it was checked, and the result.

A result that begins with "part" is not a pass; it says how far the reading
got. A row that names neither a check nor a result is refused, so "not
checked" always says how somebody would look. [reviews/](reviews/) is a
conversation about proposals, and nothing in it is a requirement.

The specification has more than 10,000 lines. Search it, and read one
section at a time. Name the number of the rule in your answer, so that
the user can look it up. When the text does not answer a question, say
so.

## The two tables

[rule_register.tsv](rule_register.tsv) has a column for each of `rule`,
`strength`, `state`, `check`, `result`, and the text of the rule.

[rule_gate.tsv](rule_gate.tsv) has `rule`, `scope` (`gate`, or `deferred` for
a rule that can wait past the first release), `cause` (the kind of act that
clears it), and `where` (the line of the specification that describes what is
not met). Both are written by `python3 scripts/docform.py --register`, so an
edit made by hand is lost.

The counts, when you need one: `python3 scripts/docform.py --unmet` prints every rule the
system does not meet, and then how many there are. `--gate` prints a smaller number, the
rules that hold the first release, and it is not that total.

`--keys` answers the question a plan asks: of the rules that are not
met, which ones another not-met rule names, and so which come first. Four
name [18.10-7], more than any other.

## Check the repository before you call it sound

```sh
python3 scripts/docform.py               # the form of the text, the gate, and the commits it cites
python3 scripts/docform.py --selftest    # the checker still catches a planted fault
python3 scripts/publish.py --selftest    # the publisher still does too
```

`python3 scripts/publish.py` without `--selftest` writes the web page and the book into `build/`. It needs
Graphviz, and WeasyPrint for the book. Say which of these you ran, and quote what it printed. A claim that
the text is in good form, made without running the first command, is a guess.

## Change something

[CONTRIBUTING.md](CONTRIBUTING.md) has the rules for the text, and the commands to run.
Two write a list, one writes the page and the book, and three check. Do not type the number of
a new rule, and do not edit [rule_register.tsv](rule_register.tsv), the list of terms, or
the files in `reviews/` by hand: programs write them.

Open an issue or a pull request only when the user asks for it. A
security flaw never goes into a public issue: [SECURITY.md](SECURITY.md) says where
it goes.
