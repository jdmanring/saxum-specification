# For an AI agent that helps somebody with this repository

This is the specification of Saxum Linux: text in one file,
`saxum_system_reference_v0.13.md`, and two small programs that check it.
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
| which section has a subject | `SECTIONS.md` |
| what a rule asks, such as [9.1-2] | search the specification for `[9.1-2]` |
| all rules, with their text | `python3 scripts/docform.py --rules` |
| whether it is met | the same number in `rule_register.tsv` |
| what is known not to work yet | `python3 scripts/docform.py --unmet` |
| what nobody has checked yet | "not checked" in the third column of `rule_register.tsv`. Do not call it working |
| what the first release waits for | `python3 scripts/docform.py --gate`, read from `rule_gate.tsv` |
| an idea, such as IBP-2 | search `reviews/` for the number; its part says what became of it |
| why something was turned down | "Not chosen" in the section, and `reviews/` |
| where a claim comes from | `reference/sources.md` |
| how it differs from other systems | `reference/specification-comparison.md` |
| what is planned | `ROADMAP.md` |
| what a file here is for | `README.md`, "What is here" |

`rule_register.tsv` has one row for each rule: its strength, its state, how it
was checked, and the result. A result that begins with "part" is not a pass;
it says how far the reading got. A row that names neither a check nor a result
is refused, so "not checked" always says how somebody would look. `reviews/`
is a conversation about proposals, and nothing in it is a requirement.

The specification has more than 10,000 lines. Search it, and read one
section at a time. Name the number of the rule in your answer, so that
the user can look it up. When the text does not answer a question, say
so.

## Change something

`CONTRIBUTING.md` has the rules for the text, and the commands to run.
Two of them write a list; two check the result. Do not type the number of
a new rule, and do not edit `rule_register.tsv`, the list of terms, or
the files in `reviews/` by hand: programs write them.

Open an issue or a pull request only when the user asks for it. A
security flaw never goes into a public issue: `SECURITY.md` says where
it goes.
