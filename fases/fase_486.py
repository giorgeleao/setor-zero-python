# -*- coding: utf-8 -*-
"""Fase 486 — Classificar leituras com expressão condicional em list comprehension."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "cargas": [30, 85, 50, 95]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba ['ALTO' if c >= 80 else 'OK' for c in cargas] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "cargas": [30, 85, 50, 95]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(1 for c in cargas if c >= 80) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 486,
    "titulo": "Rótulo de Carga",
    "conceito_logica": "Aplicar if/else inline dentro de list comprehension",
    "boas_vindas_aria": "Fase 486: rotular cada carga em uma linha acelera a triagem do setor.",
    "missoes": [
        {
            "titulo": "Rotular cargas >= 80 como 'ALTO' e demais como 'OK'",
            "objetivo": "Use print([\"ALTO\" if c >= 80 else \"OK\" for c in cargas]) para exibir os rótulos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Expressões ternárias ficam antes do for para transformar cada item em um rótulo."]},
                {"titulo": "História e contexto", "paragrafos": ["Classifique cargas = [30, 85, 50, 95]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = [10, 90]\nprint(["HI" if x >= 50 else "LO" for x in xs])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [\"ALTO\" if c >= 80 else \"OK\" for c in cargas] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Cargas rotuladas! Energia atual: {energia}.",
            "dicas": ["Escreva print([\"ALTO\" if c >= 80 else \"OK\" for c in cargas])."],
        },
        {
            "titulo": "Contar quantas cargas estão em nível 'ALTO' (>= 80)",
            "objetivo": "Use print(sum(1 for c in cargas if c >= 80)) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar 1 para cada c >= 80 conta ocorrências de pico sem criar lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantas cargas atingiram pelo menos 80."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 90, 80]\nprint(sum(1 for x in xs if x >= 50))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for c in cargas if c >= 80) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem de picos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for c in cargas if c >= 80))."],
        },
    ],
}
