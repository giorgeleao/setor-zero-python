# -*- coding: utf-8 -*-
"""Fase 368 — Calcular percentual arredondado com round() em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "parte": 3, "total": 4}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina pct(parte, total) retornando round((parte / total) * 100, 1), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "parte": 3, "total": 4}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba pct(parte, total) >= 70 com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 368,
    "titulo": "Percentual de Carga",
    "conceito_logica": "Calcular percentual arredondado em função e testar meta mínima",
    "boas_vindas_aria": "Fase 368: pct() resume proporções em porcentagem com uma casa decimal.",
    "missoes": [
        {
            "titulo": "Criar pct(parte, total) e calcular para parte=3, total=4",
            "objetivo": "Defina pct(parte, total) retornando round((parte / total) * 100, 1), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir parte por total, multiplicar por 100 e arredondar com round(..., 1) gera o percentual."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o percentual de parte = 3 sobre total = 4."]},
                {"titulo": "Exemplo neutro", "exemplo": "def taxa(a, b):\n    return round((a / b) * 100, 1)\n\nprint(taxa(1, 2))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina pct(parte, total), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Percentual calculado! Energia atual: {energia}.",
            "dicas": ["Retorne round((parte / total) * 100, 1) e chame print(pct(parte, total))."],
        },
        {
            "titulo": "Verificar se pct(parte, total) >= 70",
            "objetivo": "Use print(pct(parte, total) >= 70) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar o retorno de pct() com 70 confirma se o lote atingiu a margem mínima."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se a carga percentual é >= 70."]},
                {"titulo": "Exemplo neutro", "exemplo": "def taxa(a, b):\n    return round((a / b) * 100, 1)\n\nprint(taxa(4, 5) >= 70)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba pct(parte, total) >= 70 usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Margem percentual verificada! Energia atual: {energia}.",
            "dicas": ["Escreva print(pct(parte, total) >= 70)."],
        },
    ],
}
