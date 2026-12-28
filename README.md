# Grande Sono ou Mão na Massa? Saiba o que pode esperar a próxima IA

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Grande Sono ou Mão na Massa?](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-grande-sono/guia/)

## O que é

Você estuda uma ferramenta de IA até tarde e, meses depois, o modelo novo faz aquilo sozinho. Este kit grátis ajuda você a decidir, tarefa por tarefa, se espera a próxima IA ou se começa agora. Traz uma folha com 4 perguntas, um programa que guarda o que a IA ainda erra no seu trabalho e mostra o que mudou no modelo novo, e a escada para deixar a IA trabalhando enquanto você dorme. A decisão só pede um chat de IA; o programa pede Python 3.

## 📖 Guia de uso

**https://linnoff88-dev.github.io/arckhe-grande-sono/guia/**

Construir do zero: **[PLAYBOOK.md](PLAYBOOK.md)**

## Peça para a sua IA

```
Quero decidir se uma tarefa minha com IA pode esperar o próximo modelo ou se vale começar agora.
Me pergunte, uma pergunta por vez, e espere a minha resposta: qual é a tarefa e o objetivo; para quando preciso; o que a IA erra hoje; se o erro é limite da IA ou se falta uma regra minha no pedido; o que eu faria agora e que serviria também no próximo modelo.
No fim, diga: esperar ou começar, por quê, e o que devo guardar como teste. Se faltar uma regra minha, escreva a regra comigo.
Se você consegue ler sites e mexer em arquivos, leia antes https://github.com/linnoff88-dev/arckhe-grande-sono e me ofereça o "meu teste de modelo" do kit. Não instale nem mude nada sem o meu sim. Não peça dados de clientes, de saúde nem das minhas finanças.
```

## Quanto custa

O guia, as folhas e o programa são grátis e abertos. O programa roda no seu computador e não chama IA nem serviço pago por uso. Para testar um modelo, você usa o chat que já tem: muitos têm plano sem custo, com limite, e outros pedem assinatura. Confira o preço no site oficial de cada um.

## O que vem no kit

Este kit serve para você saber o que pode esperar a próxima IA e em que acelerar já. Para isso, você recebe:

**As peças principais**

- **[Esperar ou acelerar](kit/esperar-ou-acelerar.md)**: a folha com as 4 perguntas, as tabelas e o espaço para a sua decisão.
- **[Meu teste de modelo](kit/meu-teste-de-modelo/meu_teste.py)**: guarda o que a IA ainda erra e mostra o que mudou no modelo novo.
- **[Os três caminhos e a escada](kit/tres-caminhos.md)**: os degraus AL5 a AL7 e a ficha para soltar a primeira tarefa com limite.

**O que vem junto**

- **[Um exemplo real](kit/meu-teste-de-modelo/exemplo/LEIA.md)**: 5 tarefas nossas em 2 modelos, com as respostas inteiras e o placar.
- **[Os testes do programa](kit/meu-teste-de-modelo/test_meu_teste.py)**: 12 conferências automáticas.
- **[Playbook](PLAYBOOK.md)** e **[fontes](FONTES.md)**: como montar do zero, e de onde veio cada fato.

---

## Instalação técnica

Python 3.8 ou mais novo, só biblioteca padrão. Testado em Linux com Python 3.12, em 27/12/2026. As mensagens do programa são em português.

```bash
git clone https://github.com/linnoff88-dev/arckhe-grande-sono.git
cd grande-sono/kit/meu-teste-de-modelo
python3 -m unittest
```

Guardar uma tarefa, levar o pedido para o chat, trazer a resposta e ver o placar:

```bash
python3 meu_teste.py guardar --tarefa resumo --pedido "Resuma em exatamente 50 palavras: ..." --certo "50 palavras" --palavras 50
python3 meu_teste.py pedido --tarefa resumo
python3 meu_teste.py registrar --tarefa resumo --modelo "modelo A" --resposta resposta.txt
python3 meu_teste.py placar
```

| Opção de `guardar` | O que o programa confere sozinho |
|---|---|
| `--palavras N` · `--linhas N` | o total exato de palavras ou de linhas |
| `--min-linha N` · `--max-linha N` | o tamanho de cada linha, contando espaços |
| `--contem X` · `--nao-contem X` | um trecho que precisa ter ou não pode ter (dá para repetir) |
| `--causa regra` | o erro é falta de uma regra sua; o placar avisa que esperar não resolve |

Sem nenhuma dessas regras, quem confere é você: use `--passou` ou `--falhou` ao registrar. `--resposta -` lê o texto colado no terminal. As anotações ficam em `meu-teste.json`, na pasta em que você roda; troque com `--arquivo`, antes do comando. O arquivo guarda as respostas inteiras: não ponha nele dado de cliente.

Exemplo pronto: `cd exemplo && python3 ../meu_teste.py placar`.

## O processo, do início ao fim

1. 🧠 **Decidir**: responda às 4 perguntas de [esperar-ou-acelerar.md](kit/esperar-ou-acelerar.md) para uma tarefa.
2. 🧠 **Guardar o erro**: `python3 meu_teste.py guardar …`
3. 🧠 **Testar o modelo**: `python3 meu_teste.py pedido --tarefa …`, cole no chat e salve a resposta.
4. ⚙️ **Registrar e comparar**: `python3 meu_teste.py registrar …` e `python3 meu_teste.py placar`.
5. 🧠 **A cada modelo novo**: repita os passos 3 e 4 com as mesmas tarefas.
6. 🧠 **Soltar um degrau**: preencha a ficha de [tres-caminhos.md](kit/tres-caminhos.md).
7. 🤖 **Manter o projeto**: arte em `arte/gera.sh`; guia em `guia/` (PT, EN, ES). ⚙️ `git push` publica pelo GitHub Actions.
