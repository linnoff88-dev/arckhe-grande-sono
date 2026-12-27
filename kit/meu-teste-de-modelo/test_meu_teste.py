import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import meu_teste as m


class Teste(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory(); self.addCleanup(self.dir.cleanup)
        self.arq = str(Path(self.dir.name) / "t.json")

    def roda(self, *a):
        o, e = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
            c = m.main(["--arquivo", self.arq, *a])
        return c, o.getvalue() + e.getvalue()

    def resp(self, texto):
        p = Path(self.dir.name) / "r.txt"; p.write_text(texto, encoding="utf-8"); return str(p)

    def guarda(self, nome="t", *extra):
        return self.roda("guardar", "--tarefa", nome, "--pedido", "faça", "--certo", "bom", *extra)

    def reg(self, modelo, texto, *extra, tarefa="t"):
        return self.roda("registrar", "--tarefa", tarefa, "--modelo", modelo, "--resposta", self.resp(texto), *extra)

    def test_passou_a_funcionar(self):
        self.guarda("t", "--palavras", "3")
        self.assertIn("AINDA ERRA", self.reg("velho", "uma duas")[1])
        self.assertIn("PASSOU", self.reg("novo", "uma duas três")[1])
        s = self.roda("placar")[1]
        self.assertIn("PASSOU A FUNCIONAR\n- t: errava com velho, passou com novo", s)
        self.assertNotIn("PODE ESPERAR", s)

    def test_voltou_a_errar(self):
        self.guarda("t", "--contem", "sim")
        self.reg("velho", "SIM"); self.reg("novo", "não")
        self.assertIn("VOLTOU A ERRAR", self.roda("placar")[1])

    def test_falta_de_regra_nao_manda_esperar(self):
        self.guarda("t", "--causa", "regra")
        self.reg("novo", "aceite", "--falhou")
        s = self.roda("placar")[1]
        self.assertIn("ESPERAR NÃO RESOLVE", s); self.assertNotIn("PODE ESPERAR", s)

    def test_sem_regra_exige_a_pessoa(self):
        self.guarda()
        c, s = self.reg("a", "oi")
        self.assertEqual(c, 1); self.assertIn("Só você sabe conferir", s)
        self.assertEqual(json.loads(Path(self.arq).read_text())["resultados"], [])

    def test_pessoa_nao_passa_por_cima_da_regra(self):
        self.guarda("t", "--palavras", "3")
        self.assertEqual(self.reg("a", "uma", "--passou")[0], 1)

    def test_pessoa_pode_reprovar_o_que_a_regra_aceitou(self):
        self.guarda("t", "--palavras", "3")
        self.assertIn("AINDA ERRA", self.reg("a", "um dois três", "--falhou", "--nota", "sem sentido")[1])

    def test_cada_regra(self):
        r = {"linhas": 2, "max_linha": 4, "nao_contem": ["x"]}
        self.assertEqual(m.conferir(r, "abcd\n\nabc"), [])
        self.assertEqual(len(m.conferir(r, "abcdx")), 3)
        self.assertEqual(len(m.conferir({"min_linha": 4}, "abcd\nabc")), 1)

    def test_tarefa_repetida_e_desconhecida(self):
        self.guarda()
        self.assertEqual(self.guarda()[0], 1)
        self.assertEqual(self.reg("a", "x", tarefa="outra")[0], 1)

    def test_resposta_vazia_e_arquivo_que_nao_existe(self):
        self.guarda()
        self.assertEqual(self.reg("a", "  ", "--passou")[0], 1)
        self.assertEqual(self.roda("registrar", "--tarefa", "t", "--modelo", "a", "--resposta", "/nao/existe", "--passou")[0], 1)

    def test_arquivo_estragado_fica_intacto(self):
        Path(self.arq).write_text("{quebrado")
        self.assertEqual(self.guarda()[0], 1)
        self.assertEqual(Path(self.arq).read_text(), "{quebrado")

    def test_repetir_no_mesmo_modelo_vale_o_ultimo(self):
        self.guarda("t", "--palavras", "1")
        self.reg("a", "um dois"); self.reg("a", "um")
        s = self.roda("placar")[1]
        self.assertIn("passou", s); self.assertNotIn("PODE ESPERAR", s)

    def test_pedido_sai_igual(self):
        self.guarda()
        self.assertEqual(self.roda("pedido", "--tarefa", "t")[1], "faça\n")


if __name__ == "__main__":
    unittest.main()
