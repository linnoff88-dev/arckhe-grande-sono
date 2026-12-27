#!/usr/bin/env python3
"""meu_teste.py: guarda o que a IA ainda erra no SEU trabalho e mostra o que mudou a cada modelo novo.

Não chama IA nem internet. Você copia o pedido, cola no seu chat, traz a resposta e o programa anota.

  python3 meu_teste.py guardar  --tarefa resumo --pedido "Resuma em 50 palavras: ..." --certo "50 palavras exatas" --palavras 50
  python3 meu_teste.py pedido   --tarefa resumo
  python3 meu_teste.py registrar --tarefa resumo --modelo "modelo A" --resposta resposta.txt
  python3 meu_teste.py registrar --tarefa convite --modelo "modelo A" --resposta - --falhou --nota "aceitou o que eu recusaria"
  python3 meu_teste.py placar
"""
import argparse
import json
import os
import sys
from datetime import date
from pathlib import Path

CAUSAS = {"ia": "limite da IA", "regra": "falta a minha regra"}


class Erro(Exception):
    """Mensagem para a pessoa, sem rastro de programa."""


def abrir(arq):
    if not Path(arq).exists():
        return {"tarefas": {}, "resultados": []}
    try:
        d = json.loads(Path(arq).read_text(encoding="utf-8"))
        if not isinstance(d["tarefas"], dict) or not isinstance(d["resultados"], list):
            raise ValueError
        return d
    except (ValueError, KeyError, TypeError):
        raise Erro(f"{arq} está estragado ou não é deste programa. Nada foi mudado.")


def salvar(arq, d):
    tmp = Path(f"{arq}.tmp")
    tmp.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    os.replace(tmp, arq)


def ler_texto(origem):
    """'-' lê o que foi colado no terminal; o resto é um arquivo."""
    if origem == "-":
        return sys.stdin.read().strip()
    p = Path(origem)
    if not p.is_file():
        raise Erro(f"Não achei o arquivo {origem}.")
    return p.read_text(encoding="utf-8").strip()


def conferir(regras, texto):
    """Lista do que a resposta descumpriu; None se a tarefa não tem regra que o programa saiba conferir."""
    if not regras:
        return None
    erros = []
    linhas = [x.strip() for x in texto.splitlines() if x.strip()]
    if "palavras" in regras and len(texto.split()) != regras["palavras"]:
        erros.append(f"tem {len(texto.split())} palavras, eram {regras['palavras']}")
    if "linhas" in regras and len(linhas) != regras["linhas"]:
        erros.append(f"tem {len(linhas)} linhas, eram {regras['linhas']}")
    if "max_linha" in regras and linhas:
        maior = max(len(x) for x in linhas)
        if maior > regras["max_linha"]:
            erros.append(f"linha com {maior} letras e espaços, o limite era {regras['max_linha']}")
    if "min_linha" in regras and linhas:
        menor = min(len(x) for x in linhas)
        if menor < regras["min_linha"]:
            erros.append(f"linha com {menor} letras e espaços, o mínimo era {regras['min_linha']}")
    for x in regras.get("contem", []):
        if x.lower() not in texto.lower():
            erros.append(f"falta “{x}”")
    for x in regras.get("nao_contem", []):
        if x.lower() in texto.lower():
            erros.append(f"não podia ter “{x}”")
    return erros


def guardar(d, a):
    if a.tarefa in d["tarefas"]:
        raise Erro(f"A tarefa “{a.tarefa}” já existe. Use outro nome: mudar o pedido no meio estraga a comparação.")
    regras = {k: v for k, v in (("palavras", a.palavras), ("linhas", a.linhas), ("max_linha", a.max_linha),
                                ("min_linha", a.min_linha),
                                ("contem", a.contem), ("nao_contem", a.nao_contem)) if v}
    d["tarefas"][a.tarefa] = {"pedido": a.pedido, "certo": a.certo, "causa": a.causa, "regras": regras,
                              "desde": str(date.today())}
    return f"Guardada: {a.tarefa}. Agora copie o pedido com: pedido --tarefa {a.tarefa}"


def registrar(d, a):
    t = d["tarefas"].get(a.tarefa)
    if not t:
        raise Erro(f"Não conheço a tarefa “{a.tarefa}”. Guardadas: {', '.join(d['tarefas']) or 'nenhuma'}.")
    texto = ler_texto(a.resposta)
    if not texto:
        raise Erro("A resposta veio vazia. Nada foi anotado.")
    erros = conferir(t["regras"], texto)
    if erros:
        passou, como = False, "programa"
        if a.passou:
            raise Erro("O programa conferiu e não passou: " + "; ".join(erros) + ". Nada foi anotado.")
    elif a.passou or a.falhou:
        passou, como = bool(a.passou), "pessoa"
    elif erros is None:
        raise Erro(f"Só você sabe conferir esta. O certo é: {t['certo']}. Repita com --passou ou --falhou.")
    else:
        passou, como = True, "programa"
    nota = "; ".join(x for x in [*(erros or []), a.nota] if x)
    d["resultados"].append({"tarefa": a.tarefa, "modelo": a.modelo, "data": a.data or str(date.today()),
                            "passou": passou, "quem_conferiu": como, "nota": nota, "resposta": texto})
    return f"{'PASSOU' if passou else 'AINDA ERRA'}: {a.tarefa} com {a.modelo}" + (f" ({nota})" if nota else "")


def placar(d):
    if not d["resultados"]:
        return "Nenhum resultado ainda. Guarde uma tarefa e registre a primeira resposta."
    modelos = list(dict.fromkeys(r["modelo"] for r in d["resultados"]))      # na ordem em que você testou
    ultimo = {(r["tarefa"], r["modelo"]): r for r in d["resultados"]}        # vale o registro mais novo
    larg = max(len(t) for t in [*d["tarefas"], "tarefa"])
    out = ["  ".join(["tarefa".ljust(larg), *modelos])]
    grupos = {"PASSOU A FUNCIONAR": [], "VOLTOU A ERRAR": [], "PODE ESPERAR O PRÓXIMO MODELO": [],
              "ESPERAR NÃO RESOLVE: ESCREVA A SUA REGRA": []}
    for t, dados in d["tarefas"].items():
        cel = [ultimo.get((t, m)) for m in modelos]
        out.append("  ".join([t.ljust(larg), *[("-" if c is None else "passou" if c["passou"] else "erra").ljust(len(m))
                                               for c, m in zip(cel, modelos)]]).rstrip())
        feitos = [c for c in cel if c]
        if not feitos:
            continue
        fim, antes = feitos[-1], feitos[-2] if len(feitos) > 1 else None
        if fim["passou"]:
            if antes and not antes["passou"]:
                grupos["PASSOU A FUNCIONAR"].append(f"{t}: errava com {antes['modelo']}, passou com {fim['modelo']}")
        else:
            if antes and antes["passou"]:
                grupos["VOLTOU A ERRAR"].append(f"{t}: passava com {antes['modelo']}, errou com {fim['modelo']}")
            chave = "ESPERAR NÃO RESOLVE: ESCREVA A SUA REGRA" if dados["causa"] == "regra" else "PODE ESPERAR O PRÓXIMO MODELO"
            grupos[chave].append(f"{t}: {fim['nota'] or 'sem nota'}")
    for nome, itens in grupos.items():
        if itens:
            out += ["", nome, *[f"- {x}" for x in itens]]
    return "\n".join(out)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--arquivo", default="meu-teste.json", help="onde ficam as anotações (padrão: meu-teste.json)")
    s = p.add_subparsers(dest="acao", required=True)
    g = s.add_parser("guardar", help="guarda uma tarefa que a IA ainda erra")
    g.add_argument("--tarefa", required=True); g.add_argument("--pedido", required=True)
    g.add_argument("--certo", required=True, help="como você sabe que ficou certo")
    g.add_argument("--causa", choices=CAUSAS, default="ia", help="ia = limite da IA; regra = falta a sua regra no pedido")
    g.add_argument("--palavras", type=int); g.add_argument("--linhas", type=int)
    g.add_argument("--max-linha", type=int, help="máximo de letras e espaços por linha")
    g.add_argument("--min-linha", type=int, help="mínimo de letras e espaços por linha")
    g.add_argument("--contem", action="append"); g.add_argument("--nao-contem", action="append")
    q = s.add_parser("pedido", help="mostra o pedido para copiar"); q.add_argument("--tarefa", required=True)
    r = s.add_parser("registrar", help="anota a resposta de um modelo")
    r.add_argument("--tarefa", required=True); r.add_argument("--modelo", required=True)
    r.add_argument("--resposta", required=True, help="arquivo com a resposta, ou - para colar no terminal")
    r.add_argument("--nota"); r.add_argument("--data")
    v = r.add_mutually_exclusive_group(); v.add_argument("--passou", action="store_true"); v.add_argument("--falhou", action="store_true")
    s.add_parser("placar", help="mostra o que mudou de um modelo para o outro")
    a = p.parse_args(argv)
    try:
        d = abrir(a.arquivo)
        if a.acao == "placar":
            print(placar(d))
        elif a.acao == "pedido":
            if a.tarefa not in d["tarefas"]:
                raise Erro(f"Não conheço a tarefa “{a.tarefa}”.")
            print(d["tarefas"][a.tarefa]["pedido"])
        else:
            msg = (guardar if a.acao == "guardar" else registrar)(d, a)
            salvar(a.arquivo, d)
            print(msg)
    except Erro as e:
        print(e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
