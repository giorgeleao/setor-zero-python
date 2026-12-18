# -*- coding: utf-8 -*-
"""Fase 309 — Calcular participação percentual arredondada em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "parte": 45, "todo": 200}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina pct(parte, todo) retornando round((parte / todo) * 100, 1), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "partes": [50, 150], "todo": 200}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [pct(p, todo) for p in partes] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 309,
    "titulo": "Participação Percentual",
    "conceito_logica": "Calcular percentual arredondado (parte / todo * 100) em função reutilizável",
    "boas_vindas_aria": "Fase 309: pct(parte, todo) converte frações em percentuais com 1 casa decimal.",
    "missoes": [
        {
            "titulo": "Criar pct(parte, todo) e calcular participação de parte (45) em todo (200)",
            "objetivo": "Defina pct(parte, todo) retornando round((parte / todo) * 100, 1), chame com parte, todo e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir parte por todo, multiplicar por 100 e arredondar com 1 casa calcula a participação percentual."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule qual percentual parte = 45 representa de todo = 200."]},
                {"titulo": "Exemplo neutro", "exemplo": "def taxa(a, b):\n    return round((a / b) * 100, 1)\n\nprint(taxa(25, 100))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina pct(parte, todo), chame com parte, todo e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Percentual calculado por função! Energia atual: {energia}.",
            "dicas": ["Retorne round((parte / todo) * 100, 1) e chame print(pct(parte, todo))."],
        },
        {
            "titulo": "Calcular pct(p, todo) para cada item de partes",
            "objetivo": "Use print([pct(p, todo) for p in partes]) para exibir os percentuais.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Reutilizar pct(p, todo) em uma compreensão calcula a participação de cada parcela."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule os percentuais de partes = [50, 150] sobre todo = 200."]},
                {"titulo": "Exemplo neutro", "exemplo": "def taxa(a, b):\n    return round((a / b) * 100, 1)\n\nxs = [10, 40]\nprint([taxa(x, 100) for x in xs])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [pct(p, todo) for p in partes] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Percentuais das parcelas exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([pct(p, todo) for p in partes])."],
        },
    ],
}
