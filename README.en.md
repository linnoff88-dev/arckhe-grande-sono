# Grande Sono (Big Sleep) or Hands On? Know what can wait for the next AI

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Grande Sono or Hands On?](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-grande-sono/guia/en/)

## What it is

You study an AI tool late into the night and, months later, the new model does that on its own. This free kit helps you decide, task by task, whether to wait for the next AI or start now. It includes a sheet with 4 questions, a program that records what AI still gets wrong in your work and shows what changed in the new model, and the ladder for letting AI work while you sleep. Making the decision only takes an AI chat; the program requires Python 3.

Note: the files in the `kit` folder and FONTES.md are only available in Portuguese.

## 📖 User guide

**https://linnoff88-dev.github.io/arckhe-grande-sono/guia/en/**

Build from scratch: **[PLAYBOOK.en.md](PLAYBOOK.en.md)**

## Ask your AI

```
I want to decide whether one of my AI tasks can wait for the next model or whether it's worth starting now.
Ask me, one question at a time, and wait for my answer: what the task and the goal are; when I need it by; what the AI gets wrong today; whether the error is a limit of the AI or a rule of mine is missing from the prompt; what I would do now that would also be useful with the next model.
At the end, tell me: wait or start, why, and what I should save as a test. If a rule of mine is missing, write the rule with me.
If you can read websites and work with files, first read https://github.com/linnoff88-dev/arckhe-grande-sono and offer me the kit's "my model test". Don't install or change anything without my yes. Don't ask for client data, health data or data about my finances.
```

## How much it costs

The guide, the sheets and the program are free and open. The program runs on your computer and doesn't call any AI or pay-per-use service. To test a model, you use the chat you already have: many have a free plan, with limits, and others require a subscription. Check the price on each one's official website.

## What's in the kit

This kit helps you know what can wait for the next AI and what to speed up on right away. For that, you get:

**The main pieces**

- **[Wait or accelerate](kit/esperar-ou-acelerar.md)**: the sheet with the 4 questions, the tables and the space for your decision.
- **[My model test](kit/meu-teste-de-modelo/meu_teste.py)**: records what AI still gets wrong and shows what changed in the new model.
- **[The three paths and the ladder](kit/tres-caminhos.md)**: the AL5 to AL7 rungs and the form for handing off your first task with limits.

**What comes with them**

- **[A real example](kit/meu-teste-de-modelo/exemplo/LEIA.md)**: 5 of our tasks on 2 models, with the full answers and the scoreboard.
- **[The program's tests](kit/meu-teste-de-modelo/test_meu_teste.py)**: 12 automated checks.
- **[Playbook](PLAYBOOK.en.md)** and **[sources](FONTES.md)**: how to build it from scratch, and where each fact came from.

---

## Technical installation

Python 3.8 or newer, standard library only. Tested on Linux with Python 3.12, on December 27, 2026. The program's messages are in Portuguese.

```bash
git clone https://github.com/linnoff88-dev/arckhe-grande-sono.git
cd grande-sono/kit/meu-teste-de-modelo
python3 -m unittest
```

Save a task, take the prompt to the chat, bring back the answer and see the scoreboard:

```bash
python3 meu_teste.py guardar --tarefa resumo --pedido "Resuma em exatamente 50 palavras: ..." --certo "50 palavras" --palavras 50
python3 meu_teste.py pedido --tarefa resumo
python3 meu_teste.py registrar --tarefa resumo --modelo "modelo A" --resposta resposta.txt
python3 meu_teste.py placar
```

| `guardar` option | What the program checks on its own |
|---|---|
| `--palavras N` · `--linhas N` | the exact total of words or lines |
| `--min-linha N` · `--max-linha N` | the length of each line, counting spaces |
| `--contem X` · `--nao-contem X` | a passage that must or must not be there (can be repeated) |
| `--causa regra` | the error is due to a missing rule of yours; the scoreboard warns that waiting won't fix it |

Without any of these rules, you are the one who checks: use `--passou` or `--falhou` when recording. `--resposta -` reads the text pasted into the terminal. The notes are stored in `meu-teste.json`, in the folder where you run it; change this with `--arquivo`, before the command. The file stores the full answers: don't put client data in it.

Ready-made example: `cd exemplo && python3 ../meu_teste.py placar`.

## The process, from start to finish

1. 🧠 **Decide**: answer the 4 questions in [esperar-ou-acelerar.md](kit/esperar-ou-acelerar.md) for one task.
2. 🧠 **Save the error**: `python3 meu_teste.py guardar …`
3. 🧠 **Test the model**: `python3 meu_teste.py pedido --tarefa …`, paste it into the chat and save the answer.
4. ⚙️ **Record and compare**: `python3 meu_teste.py registrar …` and `python3 meu_teste.py placar`.
5. 🧠 **With every new model**: repeat steps 3 and 4 with the same tasks.
6. 🧠 **Hand off one rung**: fill in the form in [tres-caminhos.md](kit/tres-caminhos.md).
7. 🤖 **Maintain the project**: artwork in `arte/gera.sh`; guide in `guia/` (PT, EN, ES). ⚙️ `git push` publishes through GitHub Actions.
