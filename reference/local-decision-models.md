# Local models that answer closed questions, measured

SOURCE: seven open models in the GGUF format, run by `llama-server` of the llama.cpp release b13683 on
the workstation of the project (Ryzen 9 7900X3D, GeForce RTX 4070 Ti SUPER with 16 GB, Vulkan), without
a network. The licenses are read from the page of each model, and that of d1-Omni from its text
MEASURED: 2026-12-23 and 2026-12-24. Other sessions used the machine and the card at the same time, with
a load between 20 and 67, so each time below is an upper bound
SCOPE: can such a model sort the failures of this project's builds, and can it tell from a picture that
a desktop is broken. The project keeps the cases, the labels, and the
scripts, and does not publish them, because the logs and pictures are from its own machines

Nothing here binds Saxum.

## What such a model is

It gets a text or a picture together with a question and a fixed list of answers, and it returns a probability for each
answer. It writes no text. The service that made the idea known, Jev, is commercial and publishes no weights. The
request that this page uses, `POST /v1/systemone`, is also answered by `llama-server` and by Ollama, pictures included,
so a system can offer it without a program of its own. The versions tried, and the source that says both accept it, were
not recorded here.

An ordinary language model can be used in the same way when it is asked for one letter. The table below
has one for comparison.

## Sorting the failures of a build

91 pieces of real logs of this project and of nix-ninja, and 11 kinds of result: something is missing,
an error in a source file, a failed test, the network, a wrong checksum, a promised file that was not
written, a refused access, an error in the configuration, a build that was stopped, nothing wrong, and
"this text does not show why". Every label was set by reading, before any model ran.

Set A has 56 cases, and a rule with regular expressions was written from them. Set B has 35 cases that
were drawn at random afterwards. "Sure" is a probability of 0.9 or more. The time is for three questions
about one case: the median of each set, and the higher of the two.

| what answered | license | right in A | right in B | sure, and wrong | time |
|---|---|---|---|---|---|
| the rule with regular expressions | | 53 of 56 | 23 of 35 | | |
| the most frequent kind, always | | 18 of 56 | 14 of 35 | | |
| Nemotron 3.5 Decision 8B, NVIDIA, 4 bits | OpenMDW-1.1 | 52 of 56 | 31 of 35 | 6 of 77 | 0.26 s |
| Clef Flash 9B, Cloudflare, 4 bits | Apache-2.0 | 50 of 56 | 31 of 35 | 0 of 16 | 0.36 s |
| Qwen3.5-4B, an ordinary language model | Apache-2.0 | 47 of 56 | 30 of 35 | 1 of 45 | 0.46 s |
| d1-Omni-2B, Liquid AI | LFM 1.0 | 43 of 56 | 16 of 35 | 0 of 1 | 0.13 s |
| Kev-4B | Apache-2.0 | 41 of 56 | 23 of 35 | 0 of 0 | 0.18 s |
| Laya, 421M | Apache-2.0 | 11 of 56 | 12 of 35 | 59 of 82 | 0.12 s |
| Julia-1, 144M | Apache-2.0 | 10 of 56 | 3 of 35 | 12 of 17 | 0.04 s |

- **A rule is best where somebody wrote it, and the models are better on what nobody foresaw.** On set B
  the three best models are right in 30 or 31 of 35 cases and the rule in 23.
- **The models differ in how honest their probability is.** Clef Flash with 0.8 or more was right in 32
  of 33 cases and left the other 58 open. Nemotron with 0.9 or more was right in 71 of 77.
- **An ordinary model of 4B does the same work.** The benefit is in the closed question and not in the
  special kind of model.
- **The two smallest are of no use here.** Both solve the easy example of their makers, 3 of 3, which shows that the
  test reaches them and that they answer. They are sure and wrong most of the time.
- **They seldom say that a text does not show the cause.** Of the 6 cases with that label Clef Flash named
  3 and Nemotron 4.
- **Knowledge that is not in the text stays unknown.** Set A has two tests for processor features of other
  architectures, which are supposed to fail. Clef Flash and Qwen called both an error in the source, and
  Nemotron one of them.
- On the processor alone, six threads, Kev-4B took between 4 and 7 seconds for a case, and Laya 0.5 to
  0.7 seconds.

## Seeing that a desktop is broken

21 pictures of screens. 17 are real, and three of those show a real fault of Saxum: the panel and the
wallpaper are gone, and windows stand on plain black, as when the program that draws them has ended. One
picture is black, and three were damaged on purpose, in the way of a graphics driver with a wrong line
length.

Asked "what does this picture show", with seven answers to choose from, d1-Omni-2B was right in 16 of 21 cases, and Clef
Flash and Qwen3.5-4B in 18. Clef Flash and d1-Omni-2B were **wrong about all three pictures of the real fault**, and
Qwen about one of them. The two that missed all three described a wide terminal window on black as a text console.

Four narrow questions with the answer yes or no about the same pictures gave this:

| question | d1-Omni-2B | Clef Flash | Qwen3.5-4B |
|---|---|---|---|
| Is there a panel with a clock at the bottom edge? | 18 of 18 | 18 of 18 | 18 of 18 |
| Is a window with a title bar visible? | 18 of 18 | 18 of 18 | 18 of 18 |
| Is the area around the windows a picture, and not plain black? | 16 of 16 | 16 of 16 | 13 of 16 |
| Is the picture intact? | 17 of 19 | 19 of 19 | 19 of 19 |

A window without a panel is the real fault, and all three models saw it each time.

These questions were written after the first answers were known. So d1-Omni-2B was asked them again
about 13 other pictures: seven new ones, and six altered versions of the first ones. The panel was covered
in five healthy screens. The model ran on the processor alone, with six threads, and took one second for
the four questions:

| question | right |
|---|---|
| panel | 13 of 13 |
| intact | 12 of 13 |
| wallpaper | 8 of 9 |
| window | 10 of 13. The three errors are dialogs inside a game |

## What follows

1. **Facts first.** Whether `plasmashell` runs and which windows exist is known exactly, without a model.
   A picture is for what the facts cannot say: it runs and draws nothing, or it draws garbage.
2. **Narrow questions.** A person writes the rule that joins the answers ("a window and no panel"), and
   the model only looks.
3. **An answer below its limit is "unknown"**, and the limit is measured for each model and each question.
4. **It does not decide.** It ranks and describes for a person or for a rule. Others have measured that a
   text can be written so that it changes the answer of such a model (arXiv 2609.31142), and a log is
   text from outside.
5. **The license of d1-Omni does not fit.** It allows commercial use only below a yearly revenue of 10
   million dollars. Clef Flash and Qwen3.5-4B have no such limit.

## What this does not show

- The cases come from one project, and one reader labeled them. 35 and 13 are small numbers.
- Three cases are about "would the same build succeed if it were started again". That is too few to say anything about
  this question.
- No model that is made for logs, and none below 2B that takes pictures, was tried.
- Perplexity's Decider Flash was not measured here. The files available to this page for version 1.2 were not accepted
  by `llama-server` as a model for decisions, and those for 1.3 needed a changed llama.cpp.
- An encoder such as V-JEPA 2 or DINOv2 answers another question, whether two pictures are alike. It was not compared
  here.

## Sources

The licenses were compared again on 2026-12-27, on the page of each model:

- Nemotron 3.5 Decision 8B: <https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16>
- Clef Flash: <https://huggingface.co/cloudflare/clef-flash>
- Qwen3.5-4B: <https://huggingface.co/Qwen/Qwen3.5-4B>
- d1-Omni-2B: <https://huggingface.co/LiquidAI/d1-Omni-2B>
- Kev-4B: <https://huggingface.co/jaredpalmer/kev-4b>
- Laya: <https://huggingface.co/convaiinnovations/laya>
- Julia-1: <https://huggingface.co/SupersonicLabs/Julia-1>
- llama.cpp: <https://github.com/ggml-org/llama.cpp>
