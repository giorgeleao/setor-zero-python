# -*- coding: utf-8 -*-
"""Fase 493 — Filtrar entradas de dicionário com dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "scores": {"C01": 90, "C02": 60, "C10": 98},
        "corte": 80,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba {k: v for k, v in scores.items() if v >= corte} com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "scores": {"C01": 90, "C02": 60, "C10": 98},
        "corte": 80,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len([k for k, v in scores.items() if v >= corte]) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 493,
    "titulo": "Filtro de Excelência",
    "conceito_logica": "Aplicar condição if em dict comprehension para selecionar cidades de destaque",
    "boas_vindas_aria": "Fase 493: {k: v for k, v in scores.items() if v >= corte} isola os setores acima da nota de corte.",
    "missoes": [
        {
            "titulo": "Filtrar cidades com score >= corte (80) em dicionário",
            "objetivo": "Use print({k: v for k, v in scores.items() if v >= corte}) para exibir o mapa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dict comprehension aceita condição if ao final para filtrar pares chave-valor."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione de scores apenas as entradas com v >= corte."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"A": 90, "B": 40}\nprint({k: v for k, v in d.items() if v >= 70})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: v for k, v in scores.items() if v >= corte} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Cidades de destaque filtradas! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: v for k, v in scores.items() if v >= corte})."],
        },
        {
            "titulo": "Contar quantas cidades atingiram o corte",
            "objetivo": "Use print(len([k for k, v in scores.items() if v >= corte])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Contar chaves aprovadas resume a proporção de excelência do mapa."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantas cidades têm score >= corte."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"A": 90, "B": 40}\nprint(len([k for k, v in d.items() if v >= 70]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len([k for k, v in scores.items() if v >= corte]) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem de destaque exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len([k for k, v in scores.items() if v >= corte]))."],
        },
    ],
}
