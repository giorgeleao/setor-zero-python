# -*- coding: utf-8 -*-
"""Fase 354 — Identificar diferenças exclusivas entre conjuntos com ^."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "set_a": {"N1", "N2", "N3"},
        "set_b": {"N2", "N3", "N4"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(set_a ^ set_b) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "set_a": {"N1", "N2", "N3"},
        "set_b": {"N2", "N3", "N4"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(set_a ^ set_b) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 354,
    "titulo": "Diferença Simétrica",
    "conceito_logica": "Encontrar itens exclusivos de cada conjunto usando ^ e sorted()",
    "boas_vindas_aria": "Fase 354: set_a ^ set_b mantém apenas o que está em um conjunto ou no outro, nunca em ambos.",
    "missoes": [
        {
            "titulo": "Listar elementos exclusivos de set_a ^ set_b em ordem",
            "objetivo": "Use print(sorted(set_a ^ set_b)) para exibir os itens exclusivos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador ^ calcula a diferença simétrica entre dois conjuntos, excluindo a interseção."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os nodos exclusivos entre set_a e set_b."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(sorted(a ^ b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(set_a ^ set_b) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Diferença simétrica listada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(set_a ^ set_b))."],
        },
        {
            "titulo": "Contar quantos elementos exclusivos existem em set_a ^ set_b",
            "objetivo": "Use print(len(set_a ^ set_b)) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre set_a ^ set_b informa o total de divergências entre os conjuntos."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos nodos exclusivos existem entre set_a e set_b."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(len(a ^ b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(set_a ^ set_b) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de divergências exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(set_a ^ set_b))."],
        },
    ],
}
