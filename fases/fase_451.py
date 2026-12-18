# -*- coding: utf-8 -*-
"""Fase 451 — Filtrar identificadores por prefixo e sufixo com startswith()/endswith()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "codigos": ["C10_A", "C09_B", "C10_C", "C10_D"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [c for c in codigos if c.startswith('C10_')] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "codigos": ["C10_A", "C09_B", "C10_C", "C10_D"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [c for c in codigos if c.endswith('_D')] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 451,
    "titulo": "Pórtico da Cidade 10",
    "conceito_logica": "Filtrar strings por prefixo e sufixo usando .startswith() e .endswith()",
    "boas_vindas_aria": "Fase 451: bem-vindo à Cidade 10! Filtre os códigos do setor antes de prosseguir.",
    "missoes": [
        {
            "titulo": "Selecionar códigos que começam com 'C10_'",
            "objetivo": "Use print([c for c in codigos if c.startswith(\"C10_\")]) para exibir os códigos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .startswith() verifica o início da string e facilita o roteamento por setor."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe em codigos os identificadores pertencentes à Cidade 10."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["S1_A", "S2_B", "S1_C"]\nprint([x for x in xs if x.startswith("S1_")])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [c for c in codigos if c.startswith(\"C10_\")] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Códigos da Cidade 10 filtrados! Energia atual: {energia}.",
            "dicas": ["Escreva print([c for c in codigos if c.startswith(\"C10_\")])."],
        },
        {
            "titulo": "Selecionar códigos que terminam com '_D'",
            "objetivo": "Use print([c for c in codigos if c.endswith(\"_D\")]) para exibir os códigos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .endswith() identifica o sufixo ou papel final de um identificador."]},
                {"titulo": "História e contexto", "paragrafos": ["Encontre em codigos os itens que terminam com '_D'."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["S1_A", "S2_B", "S1_A"]\nprint([x for x in xs if x.endswith("_A")])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [c for c in codigos if c.endswith(\"_D\")] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Sufixo '_D' localizado! Energia atual: {energia}.",
            "dicas": ["Escreva print([c for c in codigos if c.endswith(\"_D\")])."],
        },
    ],
}
