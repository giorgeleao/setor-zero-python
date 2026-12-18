# -*- coding: utf-8 -*-
"""Fase 423 — Filtrar entradas de dicionário com condição em dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "carga": {"N1": 92, "N2": 30, "N3": 78},
        "piso": 70,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba {k: v for k, v in carga.items() if v >= piso} com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "carga": {"N1": 92, "N2": 30, "N3": 78},
        "piso": 70,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(k for k, v in carga.items() if v >= piso) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 423,
    "titulo": "Filtro de Mapa",
    "conceito_logica": "Selecionar pares chave-valor com if em dict comprehension",
    "boas_vindas_aria": "Fase 423: {k: v for k, v in carga.items() if v >= piso} mantém apenas nodos acima do piso.",
    "missoes": [
        {
            "titulo": "Manter apenas nodos com carga >= piso (70)",
            "objetivo": "Use print({k: v for k, v in carga.items() if v >= piso}) para exibir o mapa filtrado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Adicionar if v >= piso ao final de uma dict comprehension filtra os pares mantidos."]},
                {"titulo": "História e contexto", "paragrafos": ["Filtre carga mantendo apenas valores >= 70."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"A": 90, "B": 10}\nprint({k: v for k, v in d.items() if v >= 50})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: v for k, v in carga.items() if v >= piso} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa filtrado exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: v for k, v in carga.items() if v >= piso})."],
        },
        {
            "titulo": "Listar em ordem os códigos dos nodos aprovados",
            "objetivo": "Use print(sorted(k for k, v in carga.items() if v >= piso)) para exibir as chaves.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Iterar sobre k, v em .items() com filtro permite extrair apenas as chaves ordenadas."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os códigos de carga com valor >= 70."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"B": 90, "A": 10, "C": 80}\nprint(sorted(k for k, v in d.items() if v >= 50))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(k for k, v in carga.items() if v >= piso) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Códigos aprovados listados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(k for k, v in carga.items() if v >= piso))."],
        },
    ],
}
