"""Cada regra do conferir.py contra uma cópia estragada de propósito. Uso: python3 -B teste_conferir.py"""
import shutil
import tempfile
import unittest
from pathlib import Path

import conferir

RAIZ = Path(__file__).resolve().parent
SKILL = "plugin/skills/montar-video/SKILL.md"


class Regras(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.raiz = Path(self.tmp.name) / "p"
        shutil.copytree(RAIZ, self.raiz, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def troca(self, caminho, antes, depois):
        arquivo = self.raiz / caminho
        texto = arquivo.read_text(encoding="utf-8")
        self.assertIn(antes, texto)
        arquivo.write_text(texto.replace(antes, depois, 1), encoding="utf-8")

    def barra(self, trecho):
        erros = conferir.conferir(self.raiz)[0]
        self.assertTrue(any(trecho in e for e in erros), erros)

    def test_plugin_atual_passa(self):
        self.assertEqual(conferir.conferir(self.raiz)[0], [])

    def test_nome_fora_do_padrao(self):
        velha = self.raiz / "plugin/skills/buscar-tendencias"
        velha.rename(velha.with_name("tendencias-do-mes"))
        self.barra("não é verbo no infinitivo")
        self.barra("diferente do nome da pasta")
        self.barra("falta na tabela do README.md")

    def test_playbook_incompleto(self):
        self.troca(SKILL, "- **Nunca:**", "- Nunca:")
        self.barra('falta a linha "Nunca"')

    def test_sem_gatilho(self):
        self.troca(SKILL, "Use quando", "Serve quando")
        self.barra('não diz "Use quando"')

    def test_fora_do_vocabulario(self):
        texto = (self.raiz / SKILL).read_text(encoding="utf-8")
        linha = next(x for x in texto.splitlines() if x.startswith("- **Entrega:**"))
        self.troca(SKILL, linha, "- **Entrega:** uma lista de leads.")
        self.barra('"Entrega" não usa nenhum termo')

    def test_modo_com_outro_nome(self):
        self.troca("plugin/skills/montar-video/references/modos.md", "| `corte-musical`", "| `corte-musical-produto`")
        self.barra("modo e receita com nomes diferentes")

    def test_versoes_diferentes(self):
        self.troca("plugin/plugin.json", '"version": "', '"version": "9')
        self.barra("versões diferentes")

    def test_dado_privado(self):
        for dado in ("veja @perfil.exemplo", "https://drive.google.com/x", "+55 51 90000-0000", "/home/ana/video", r"C:\Users\ana"):
            with self.subTest(dado):
                arquivo = self.raiz / "plugin/skills/montar-video/references/nota.md"
                arquivo.write_text(dado, encoding="utf-8")
                self.barra("nota.md:1")

    def test_tabela_desatualizada(self):
        self.troca(SKILL, "- **Nunca:** ", "- **Nunca:** outra coisa; ")
        self.barra("tabela de playbooks desatualizada")


if __name__ == "__main__":
    unittest.main()
