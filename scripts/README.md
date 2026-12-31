# Programs of this repository

Both are written in Python and need no Python packages. `--selftest` checks the program itself.

| program | what it does |
|---|---|
| `docform.py` | without an option it checks the form of the specification. `--rules` prints every rule, `--unmet` what the system does not do yet, `--gate` what the first release waits for and what can wait past it, `--number` gives a number to new rules, and `--terms` and `--register` write the two lists again. `--register` also keeps `rule_gate.tsv` in step: a rule that is no longer not met leaves it, and each citation moves to where its paragraph now stands |
| `publish.py` | makes the web page, and with `--pdf` the book, in `build/`. It needs Graphviz for the figures, and WeasyPrint for the book. When one is missing and Nix is installed, Nix fetches it from its cache, and the program says so |

`docform.py` compares section 25 with a list of systemd's parts, which is in the repository of the implementation.
Without it, the program says so and checks everything else.
