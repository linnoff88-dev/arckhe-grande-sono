# Playbook: da pasta vazia ao seu teste de modelo

## O que você vai construir

Um teste só seu: as tarefas que a IA ainda erra no seu trabalho, repetidas a cada modelo novo, com um placar que diz o que mudou.

```
tarefa que falha → guardar → colar no chat → registrar → placar
                                 ↑                          |
                                 └──── modelo novo ─────────┘
```

## Antes de começar

Python 3.8 ou mais novo (testado com 3.12 em Linux, 27/12/2026) e um chat de IA. O programa é grátis e não chama IA.

## A árvore

```
grande-sono/
├── kit/
│   ├── esperar-ou-acelerar.md      a decisão em 4 perguntas
│   ├── tres-caminhos.md            os caminhos, a escada AL5 a AL7 e a ficha
│   └── meu-teste-de-modelo/
│       ├── meu_teste.py            guarda, registra e compara
│       ├── test_meu_teste.py       12 testes
│       └── exemplo/                5 tarefas reais em 2 modelos
├── guia/                           a página, em 3 idiomas
└── FONTES.md                       de onde veio cada fato
```

## Passos

1. 🧠 **Baixar.** `git clone https://github.com/linnoff88-dev/arckhe-grande-sono.git && cd grande-sono/kit/meu-teste-de-modelo`
2. ⚙️ **Conferir.** `python3 -m unittest` → `Ran 12 tests` e `OK`
3. ⚙️ **Ver o exemplo.** `(cd exemplo && python3 ../meu_teste.py placar)` → o placar com `VOLTOU A ERRAR` e `ESPERAR NÃO RESOLVE`
4. 🧠 **Guardar a sua primeira tarefa.**
   `python3 meu_teste.py guardar --tarefa aviso --pedido "Escreva um aviso de 2 linhas dizendo que fechamos às 18h." --certo "2 linhas com o horário" --linhas 2 --contem 18h`
   → `Guardada: aviso`
5. 🧠 **Testar no chat.** `python3 meu_teste.py pedido --tarefa aviso` mostra o texto. Cole numa conversa nova e salve a resposta em `resposta.txt`.
6. ⚙️ **Registrar.** `python3 meu_teste.py registrar --tarefa aviso --modelo "modelo A" --resposta resposta.txt` → `PASSOU` ou `AINDA ERRA`, com o motivo
7. ⚙️ **Comparar.** No modelo novo, repita 5 e 6 e rode `python3 meu_teste.py placar`.

## Refazer do zero com a sua IA

```
Crie um programa em Python, só com a biblioteca padrão, sem chamar IA nem internet, com quatro comandos: guardar (tarefa, pedido, como sei que está certo, causa do erro: limite da IA ou falta da minha regra), pedido (mostra o texto para copiar), registrar (modelo e resposta; confere total de palavras, linhas e trechos, ou pede que eu diga se passou) e placar (tarefas por modelo, o que passou a funcionar, o que voltou a errar, o que pode esperar e o que precisa da minha regra). Guarde tudo num arquivo JSON e nunca apague uma resposta. Escreva os testes antes e me mostre que passam.
```

## Quando repetir

Não há agendamento: repita quando sair um modelo que você pensa em usar. Rode cada tarefa sempre com o mesmo pedido, numa conversa nova. Uma resposta só é um retrato; se a decisão for cara, repita três vezes.

## Quando der errado

| Aparece | O que fazer |
|---|---|
| `Só você sabe conferir esta.` | leia a resposta e repita com `--passou` ou `--falhou` |
| `A tarefa “…” já existe.` | use outro nome; mudar o pedido no meio estraga a comparação |
| `… está estragado ou não é deste programa.` | o arquivo não foi mudado; volte à cópia anterior |
| o programa aceita, mas o texto está ruim | registre de novo com `--falhou --nota "o motivo"`; vale o registro mais novo |

## Próximo passo

Quando uma tarefa passar várias vezes seguidas, preencha a ficha do primeiro degrau em [tres-caminhos.md](kit/tres-caminhos.md).
