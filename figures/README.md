# Figures

The four figures of the published specification, as text for Graphviz. `scripts/publish.py` draws them.

| file | section | what it shows |
|---|---|---|
| `layers.dot` | 0.12 | the layers of a running machine |
| `start.dot` | 5.2 | the start of a machine, and what happens when a step fails |
| `rights.dot` | 18.6 | the ways in which a person can change the system |
| `update.dot` | 19.7 | an update, and the way back |

`publish.py` places each figure under one section, and three of them also draw others: `start.dot` shows §16,
`rights.dot` §9 and §18.2, and `update.dot` §19.3. Whoever changes any of those sections looks at the figure
too, or it drifts away from the text it draws.

What the program checks is that there are four figures, that each one draws, and that the section named for it in the
table above is in the text, so a figure cannot go missing or be placed where nothing reads it. What no program checks is
whether a drawing still describes its section: the SVG is made from the `.dot` at every build, so the two cannot
disagree, and the drift that happens is between the `.dot` and the text. That is what reading the figure beside the
section is for.

To see one alone, run `dot -Tsvg figures/start.dot > /tmp/start.svg`.
