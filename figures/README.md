# Figures

The four figures of the published specification, as text for Graphviz. `scripts/publish.py` draws them.

| file | section | what it shows |
|---|---|---|
| `layers.dot` | 0.12 | the layers of a running machine |
| `start.dot` | 5.2 | the start of a machine, and what happens when a step fails |
| `rights.dot` | 18.6 | the ways in which a person can change the system |
| `update.dot` | 19.7 | an update, and the way back |

Whoever changes one of these sections looks at its figure. To see one alone:
`dot -Tsvg figures/start.dot > /tmp/start.svg`.
