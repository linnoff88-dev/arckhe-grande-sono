# Playbook: from an empty folder to your own model test

## What you will build

A test of your own: the tasks AI still gets wrong in your work, repeated with each new model, with a scoreboard that shows what changed.

```
task that fails → save → paste into chat → record → scoreboard
                              ↑                          |
                              └──────── new model ───────┘
```

## Before you start

Python 3.8 or newer (tested with 3.12 on Linux, 2026-12-27) and an AI chat. The program is free and does not call any AI.

## The tree

```
grande-sono/
├── kit/
│   ├── esperar-ou-acelerar.md      the decision in 4 questions
│   ├── tres-caminhos.md            the paths, the AL5 to AL7 ladder and the worksheet
│   └── meu-teste-de-modelo/
│       ├── meu_teste.py            saves, records and compares
│       ├── test_meu_teste.py       12 tests
│       └── exemplo/                5 real tasks on 2 models
├── guia/                           the page, in 3 languages
└── FONTES.md                       where each fact came from
```

Note: the files in the kit folder and FONTES.md exist only in Portuguese.

## Steps

1. 🧠 **Download Grande Sono (“Big Sleep”).** `git clone https://github.com/linnoff88-dev/arckhe-grande-sono.git && cd grande-sono/kit/meu-teste-de-modelo`
2. ⚙️ **Check.** `python3 -m unittest` → `Ran 12 tests` and `OK`
3. ⚙️ **See the example.** `(cd exemplo && python3 ../meu_teste.py placar)` → the scoreboard with `VOLTOU A ERRAR` (FAILING AGAIN) and `ESPERAR NÃO RESOLVE` (WAITING WON'T FIX IT)
4. 🧠 **Save your first task.**
   `python3 meu_teste.py guardar --tarefa aviso --pedido "Escreva um aviso de 2 linhas dizendo que fechamos às 18h." --certo "2 linhas com o horário" --linhas 2 --contem 18h`
   → `Guardada: aviso` (Saved: aviso)
5. 🧠 **Test it in the chat.** `python3 meu_teste.py pedido --tarefa aviso` shows the text. Paste it into a new conversation and save the answer in `resposta.txt`.
6. ⚙️ **Record.** `python3 meu_teste.py registrar --tarefa aviso --modelo "modelo A" --resposta resposta.txt` → `PASSOU` (PASSED) or `AINDA ERRA` (STILL FAILS), with the reason
7. ⚙️ **Compare.** On the new model, repeat 5 and 6 and run `python3 meu_teste.py placar`.

## Rebuild from scratch with your AI

```
Create a program in Python, using only the standard library, without calling any AI or the internet, with four commands: guardar (task, prompt, how I know it is right, cause of the error: AI limitation or a missing rule of mine), pedido (shows the text to copy), registrar (model and answer; checks total words, lines and text snippets, or asks me to say whether it passed) and placar (tasks by model, what started working, what started failing again, what can wait and what needs my rule). Store everything in a JSON file and never delete an answer. Write the tests first and show me that they pass.
```

## When to repeat

There is no schedule: repeat when a model you are considering using comes out. Always run each task with the same prompt, in a new conversation. A single answer is only a snapshot; if the decision is expensive, repeat three times.

## When something goes wrong

| What appears | What to do |
|---|---|
| `Só você sabe conferir esta.` (Only you know how to check this one.) | read the answer and repeat with `--passou` or `--falhou` |
| `A tarefa “…” já existe.` (The task “…” already exists.) | use another name; changing the prompt midway ruins the comparison |
| `… está estragado ou não é deste programa.` (… is damaged or does not belong to this program.) | the file was not changed; go back to the previous copy |
| the program accepts it, but the text is bad | record it again with `--falhou --nota "o motivo"`; the newest record counts |

## Next step

When a task passes several times in a row, fill in the worksheet for the first rung in [tres-caminhos.md](kit/tres-caminhos.md).
