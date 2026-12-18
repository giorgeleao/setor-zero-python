# -*- coding: utf-8 -*-
"""Fase 404 — Detectar divergências exclusivas com diferença simétrica ^."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "mapa_a": {"N1", "N2", "N3"},
        "mapa_b": {"N2", "N3", "N4"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(mapa_a ^ mapa_b) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "mapa_a": {"N1", "N2", "N3"},
        "mapa_b": {"N2", "N3", "N4"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(mapa_a ^ mapa_b) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 404,
    "titulo": "Diferença Simétrica",
    "conceito_logica": "Isolar elementos exclusivos de cada conjunto usando ^",
    "boas_vindas_aria": "Fase 404: mapa_a ^ mapa_b aponta o que existe em apenas um dos mapas.",
    "missoes": [
        {
            "titulo": "Listar nodos exclusivos de mapa_a ^ mapa_b em ordem",
            "objetivo": "Use print(sorted(mapa_a ^ mapa_b)) para exibir as divergências.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador ^ retorna os elementos que estão em mapa_a ou em mapa_b, mas não em ambos."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste em ordem os nodos exclusivos de mapa_a e mapa_b."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(sorted(a ^ b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(mapa_a ^ mapa_b) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Divergências listadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(mapa_a ^ mapa_b))."],
        },
        {
            "titulo": "Contar quantas divergências existem com len(mapa_a ^ mapa_b)",
            "objetivo": "Use print(len(mapa_a ^ mapa_b)) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre mapa_a ^ mapa_b resume quantos nodos divergem entre os mapas."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos nodos exclusivos existem em mapa_a ^ mapa_b."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(len(a ^ b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(mapa_a ^ mapa_b) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de divergências exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(mapa_a ^ mapa_b))."],
        },
    ],
}
