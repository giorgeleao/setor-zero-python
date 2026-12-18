# -*- coding: utf-8 -*-
"""Fase 483 — Inverter mapeamento simples com dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "mapa": {"N1": 101, "N2": 102, "N3": 103},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba {v: k for k, v in mapa.items()} com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "mapa": {"N1": 101, "N2": 102, "N3": 103},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba {v: k for k, v in mapa.items()}[102] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 483,
    "titulo": "Espelho de Rotas",
    "conceito_logica": "Inverter pares chave-valor com {v: k for k, v in mapa.items()}",
    "boas_vindas_aria": "Fase 483: inverter o mapa permite consultar o nodo a partir da porta.",
    "missoes": [
        {
            "titulo": "Inverter chaves e valores de mapa com dict comprehension",
            "objetivo": "Use print({v: k for k, v in mapa.items()}) para exibir o mapa invertido.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Trocar v: k na dict comprehension cria um índice reverso quando os valores são únicos."]},
                {"titulo": "História e contexto", "paragrafos": ["Inverta mapa = {\"N1\": 101, \"N2\": 102, \"N3\": 103}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"A": 1, "B": 2}\nprint({v: k for k, v in d.items()})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {v: k for k, v in mapa.items()} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa invertido! Energia atual: {energia}.",
            "dicas": ["Escreva print({v: k for k, v in mapa.items()})."],
        },
        {
            "titulo": "Consultar o nodo correspondente à porta 102 no mapa invertido",
            "objetivo": "Use print({v: k for k, v in mapa.items()}[102]) para exibir 'N2'.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Acessar [102] no dicionário invertido recupera o identificador original."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra qual nodo ocupa a porta 102."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"A": 1, "B": 2}\nprint({v: k for k, v in d.items()}[2])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {v: k for k, v in mapa.items()}[102] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Consulta reversa concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print({v: k for k, v in mapa.items()}[102])."],
        },
    ],
}
