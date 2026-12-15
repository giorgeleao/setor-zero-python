# -*- coding: utf-8 -*-
"""Fase 69 — Validar prefixos e sufixos de textos com .startswith() e .endswith()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "arquivo": "relatorio_setor_02.log"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use .startswith(...) ou .endswith(...) em arquivo e exiba o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "arquivo": "relatorio_setor_02.log"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Teste se arquivo termina com '.log' usando .endswith('.log') e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 69,
    "titulo": "Validador de Arquivos",
    "conceito_logica": "Verificar início e fim de strings com .startswith() e .endswith()",
    "boas_vindas_aria": "Fase 69: .startswith() e .endswith() devolvem True ou False conforme o começo ou fim do texto.",
    "missoes": [
        {
            "titulo": "Verificar prefixo com .startswith()",
            "objetivo": "Use print(arquivo.startswith(\"relatorio\")) para testar o início do nome.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método texto.startswith(prefixo) retorna True se o texto começa com aquele prefixo."]},
                {"titulo": "História e contexto", "paragrafos": ["Temos arquivo = \"relatorio_setor_02.log\". Confira se começa com \"relatorio\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nome = "log_01.txt"\nprint(nome.startswith("log"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use .startswith() em arquivo e exiba o resultado com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Prefixo verificado! Energia atual: {energia}.",
            "dicas": ["Escreva print(arquivo.startswith(\"relatorio\"))."],
        },
        {
            "titulo": "Verificar extensão com .endswith('.log')",
            "objetivo": "Use print(arquivo.endswith(\".log\")) para confirmar o tipo de arquivo.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método texto.endswith(sufixo) retorna True se o texto termina com o sufixo informado."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme se arquivo termina com \".log\" antes de processar."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nome = "log_01.txt"\nprint(nome.endswith(".txt"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use arquivo.endswith(\".log\") e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Extensão confirmada! Energia atual: {energia}.",
            "dicas": ["Escreva print(arquivo.endswith(\".log\"))."],
        },
    ],
}