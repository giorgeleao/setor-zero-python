# -*- coding: utf-8 -*-
"""Fase 359 — Encontrar extremos em pares (nome, valor) com min() e max()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nomes": ["N1", "N2", "N3"],
        "cargas": [55, 92, 31],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba max(zip(cargas, nomes))[1] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nomes": ["N1", "N2", "N3"],
        "cargas": [55, 92, 31],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba min(zip(cargas, nomes))[1] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 359,
    "titulo": "Extremos Pareados",
    "conceito_logica": "Descobrir maior e menor nome pareado usando zip(cargas, nomes)",
    "boas_vindas_aria": "Fase 359: colocar o valor numérico primeiro em zip(cargas, nomes) facilita achar extremos.",
    "missoes": [
        {
            "titulo": "Exibir o nome com maior carga usando max(zip(cargas, nomes))[1]",
            "objetivo": "Use print(max(zip(cargas, nomes))[1]) para exibir o nome de maior carga.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em tuplas (carga, nome), max() compara primeiro pela carga e [1] devolve o nome."]},
                {"titulo": "História e contexto", "paragrafos": ["Identifique qual nodo tem a maior carga."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ns = ["A", "B"]\nvs = [10, 40]\nprint(max(zip(vs, ns))[1])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(zip(cargas, nomes))[1] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Nodo de maior carga identificado! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(zip(cargas, nomes))[1])."],
        },
        {
            "titulo": "Exibir o nome com menor carga usando min(zip(cargas, nomes))[1]",
            "objetivo": "Use print(min(zip(cargas, nomes))[1]) para exibir o nome de menor carga.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["De forma simétrica, min(zip(cargas, nomes))[1] devolve o nome com menor carga."]},
                {"titulo": "História e contexto", "paragrafos": ["Identifique qual nodo tem a menor carga."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ns = ["A", "B"]\nvs = [10, 40]\nprint(min(zip(vs, ns))[1])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba min(zip(cargas, nomes))[1] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Nodo de menor carga identificado! Energia atual: {energia}.",
            "dicas": ["Escreva print(min(zip(cargas, nomes))[1])."],
        },
    ],
}
