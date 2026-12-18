# -*- coding: utf-8 -*-
"""Fase 369 — Detectar alertas críticos em dicionário com any()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "alertas": {"N1": 20, "N2": 95, "N3": 40},
        "critico": 90,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique any(v >= critico for v in alertas.values()) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "alertas": {"N1": 20, "N2": 95, "N3": 40},
        "critico": 90,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [k for k, v in alertas.items() if v >= critico] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 369,
    "titulo": "Radar Crítico",
    "conceito_logica": "Detectar e listar chaves críticas em dicionário com any() e compreensão",
    "boas_vindas_aria": "Fase 369: any() dispara o alerta assim que algum nodo ultrapassa o limite crítico.",
    "missoes": [
        {
            "titulo": "Detectar se há alerta >= critico (90) com any()",
            "objetivo": "Use print(any(v >= critico for v in alertas.values())) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão any(v >= critico for v in alertas.values()) confirma se existe ao menos um disparo crítico."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se algum valor em alertas atinge critico = 90."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 10, "b": 80}\nprint(any(v >= 70 for v in d.values()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba any(v >= critico for v in alertas.values()) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Radar crítico acionado! Energia atual: {energia}.",
            "dicas": ["Escreva print(any(v >= critico for v in alertas.values()))."],
        },
        {
            "titulo": "Listar chaves de alertas com v >= critico",
            "objetivo": "Use print([k for k, v in alertas.items() if v >= critico]) para exibir os nodos críticos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A compreensão [k for k, v in alertas.items() if v >= critico] identifica quais nodos dispararam."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre as chaves de alertas com valor >= 90."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 10, "b": 80}\nprint([k for k, v in d.items() if v >= 70])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [k for k, v in alertas.items() if v >= critico] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Nodos críticos listados! Energia atual: {energia}.",
            "dicas": ["Escreva print([k for k, v in alertas.items() if v >= critico])."],
        },
    ],
}
