# Exemplo real: 5 tarefas nossas em dois modelos

Rodado em 27/12/2026 com o Claude Code, pela assinatura, sem ferramentas ligadas. **Uma resposta por modelo**: é um retrato, não um ranking. As respostas estão inteiras em `meu-teste.json`; o placar, em `placar.txt`.

O que ele mostrou:

- **O modelo mais novo e mais caro não ganhou em tudo.** No aviso sem a letra A, o Sonnet 5.5 acertou. O Opus 5.6 deixou passar a letra (em "funcionamento") e inventou a palavra "grefeitos". Repetindo o teste, o resultado pode mudar.
- **O título da página errou nos dois.** Não era limite da IA: o pedido não dizia a nossa regra (3 linhas de até 30 letras). Com a regra escrita, os dois acertaram na primeira. Esperar o próximo modelo não resolveria.

Para ver o placar: `python3 ../meu_teste.py placar` dentro desta pasta.
