# -*- coding: utf-8 -*-
"""Fase 179 — Detectar condições críticas em listas de dicionários com any()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "alertas": [
            {"setor": "Norte", "nivel": 2},
            {"setor": "Sul", "nivel": 5},
            {"setor": "Leste", "nivel": 1},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique se há algum alerta com nivel >= 4 usando any(a['nivel'] >= 4 for a in alertas) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "alertas": [
            {"setor": "Norte", "nivel": 2},
            {"setor": "Sul", "nivel": 5},
            {"setor": "Leste", "nivel": 1},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os 'setor' com nivel >= 4 usando list comprehension e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 179,
    "titulo": "Alerta de Pico",
    "conceito_logica": "Combinar any() e list comprehension em listas de dicionários",
    "boas_vindas_aria": "Fase 179: any() sinaliza rapidamente se algum registro ultrapassou o nível crítico.",
    "missoes": [
        {
            "titulo": "Verificar se algum alerta tem nivel >= 4 com any()",
            "objetivo": "Use print(any(a[\"nivel\"] >= 4 for a in alertas)) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar any(a[\"nivel\"] >= 4 for a in alertas) retorna True assim que encontra um registro com nível >= 4."]},
                {"titulo": "História e contexto", "paragrafos": ["Inspecione alertas e verifique se há algum registro com nível >= 4."]},
                {"titulo": "Exemplo neutro", "exemplo": 'evs = [{"p": 1}, {"p": 4}]\nprint(any(e["p"] >= 3 for e in evs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba any(a[\"nivel\"] >= 4 for a in alertas) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Verificação de pico com any() concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(any(a[\"nivel\"] >= 4 for a in alertas))."],
        },
        {
            "titulo": "Listar 'setor' dos alertas com nivel >= 4",
            "objetivo": "Use print([a[\"setor\"] for a in alertas if a[\"nivel\"] >= 4]) para exibir os setores.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar com if a[\"nivel\"] >= 4 e selecionar a[\"setor\"] aponta exatamente onde ocorreu o pico."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre quais setores possuem alerta com nível >= 4."]},
                {"titulo": "Exemplo neutro", "exemplo": 'evs = [{"area": "X", "p": 4}]\nprint([e["area"] for e in evs if e["p"] >= 3])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [a[\"setor\"] for a in alertas if a[\"nivel\"] >= 4] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Setores com alerta de pico listados! Energia atual: {energia}.",
            "dicas": ["Escreva print([a[\"setor\"] for a in alertas if a[\"nivel\"] >= 4])."],
        },
    ],
}
