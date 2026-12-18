# -*- coding: utf-8 -*-
"""Fase 454 — Identificar divergências exclusivas com diferença simétrica ^."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "plano_a": {"N1", "N2", "N3"},
        "plano_b": {"N2", "N3", "N4"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(plano_a ^ plano_b) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "plano_a": {"N1", "N2", "N3"},
        "plano_b": {"N2", "N3", "N4"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(plano_a ^ plano_b) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 454,
    "titulo": "Divergência de Planos",
    "conceito_logica": "Encontrar elementos exclusivos de cada conjunto com ^",
    "boas_vindas_aria": "Fase 454: plano_a ^ plano_b revela o que difere entre os dois planos.",
    "missoes": [
        {
            "titulo": "Listar em ordem os nodos exclusivos de plano_a ^ plano_b",
            "objetivo": "Use print(sorted(plano_a ^ plano_b)) para exibir as divergências.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador ^ mantém apenas os itens que pertencem a um dos conjuntos, mas não a ambos."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os nodos exclusivos de plano_a ou plano_b."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(sorted(a ^ b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(plano_a ^ plano_b) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Divergências listadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(plano_a ^ plano_b))."],
        },
        {
            "titulo": "Contar quantos nodos divergem entre os dois planos",
            "objetivo": "Use print(len(plano_a ^ plano_b)) para exibir a quantidade.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre plano_a ^ plano_b mede o tamanho da diferença simétrica."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos nodos exclusivos existem em plano_a ^ plano_b."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(len(a ^ b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(plano_a ^ plano_b) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem de divergências exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(plano_a ^ plano_b))."],
        },
    ],
}
