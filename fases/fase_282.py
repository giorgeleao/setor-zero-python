# -*- coding: utf-8 -*-
"""Fase 282 — Filtrar entradas de dicionário com .items() e compreensão."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "carga": {"Norte": 40, "Sul": 88, "Leste": 92, "Oeste": 30},
        "corte": 80,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(k for k, v in carga.items() if v >= corte) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "carga": {"Norte": 40, "Sul": 88, "Leste": 92, "Oeste": 30},
        "corte": 80,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(v for _, v in carga.items() if v >= corte) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 282,
    "titulo": "Regiões em Pico",
    "conceito_logica": "Selecionar chaves e somar valores de dicionário acima do corte com .items()",
    "boas_vindas_aria": "Fase 282: .items() permite filtrar regiões pelo valor e ordenar os nomes em uma única linha.",
    "missoes": [
        {
            "titulo": "Listar regiões de carga com valor >= corte (80) em ordem",
            "objetivo": "Use print(sorted(k for k, v in carga.items() if v >= corte)) para exibir as regiões.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar k, v in carga.items() com v >= corte e ordenar com sorted() lista as regiões em pico."]},
                {"titulo": "História e contexto", "paragrafos": ["Identifique em carga as regiões com valor >= corte = 80."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"B": 50, "A": 10}\nprint(sorted(k for k, v in d.items() if v >= 30))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(k for k, v in carga.items() if v >= corte) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Regiões em pico listadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(k for k, v in carga.items() if v >= corte))."],
        },
        {
            "titulo": "Somar valores de carga que estão >= corte (80)",
            "objetivo": "Use print(sum(v for _, v in carga.items() if v >= corte)) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar v apenas quando v >= corte agrega o volume das regiões em pico."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma das cargas com valor >= 80."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"B": 50, "A": 10}\nprint(sum(v for _, v in d.items() if v >= 30))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(v for _, v in carga.items() if v >= corte) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma das regiões em pico calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(v for _, v in carga.items() if v >= corte))."],
        },
    ],
}
