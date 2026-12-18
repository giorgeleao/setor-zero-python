# -*- coding: utf-8 -*-
"""Fase 435 — Calcular participação percentual em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "parte": 45, "total": 180}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina participacao_pct(parte, total) retornando round((parte / total) * 100, 1), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "parte": 45, "total": 180}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba participacao_pct(parte, total) >= 20 com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 435,
    "titulo": "Fatia do Total",
    "conceito_logica": "Calcular participação percentual com (parte / total) * 100 em função",
    "boas_vindas_aria": "Fase 435: participacao_pct() mede quanto cada canal representa no orçamento.",
    "missoes": [
        {
            "titulo": "Criar participacao_pct(parte, total) e calcular 45 de 180",
            "objetivo": "Defina participacao_pct(parte, total) retornando round((parte / total) * 100, 1), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir parte por total e multiplicar por 100 expressa a fatia relativa."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule qual percentual 45 representa de 180."]},
                {"titulo": "Exemplo neutro", "exemplo": "def pct(a, b):\n    return round((a / b) * 100, 1)\n\nprint(pct(25, 100))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina participacao_pct(parte, total), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Participação percentual calculada! Energia atual: {energia}.",
            "dicas": ["Retorne round((parte / total) * 100, 1) e chame print(participacao_pct(parte, total))."],
        },
        {
            "titulo": "Verificar se a participação atinge ao menos 20%",
            "objetivo": "Use print(participacao_pct(parte, total) >= 20) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar o percentual com 20 valida se o canal é relevante."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme se participacao_pct(parte, total) >= 20."]},
                {"titulo": "Exemplo neutro", "exemplo": "def pct(a, b):\n    return round((a / b) * 100, 1)\n\nprint(pct(25, 100) >= 20)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba participacao_pct(parte, total) >= 20 usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Relevância verificada! Energia atual: {energia}.",
            "dicas": ["Escreva print(participacao_pct(parte, total) >= 20)."],
        },
    ],
}
