# -*- coding: utf-8 -*-
"""Fase 499 — Ensaio geral antes da fase 500."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "cidades": ["C01", "C05", "C10"],
        "notas": [90, 95, 100],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba {c: n for c, n in zip(cidades, notas)} com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "cidades": ["C01", "C05", "C10"],
        "notas": [90, 95, 100],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba round(sum(notas) / len(notas), 1) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "media": 95.0, "corte": 70.0}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que compare media >= corte e exiba o resultado com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 499,
    "titulo": "Ensaio do Núcleo",
    "conceito_logica": "Integrar dict comprehension com zip(), média arredondada e função de aprovação",
    "boas_vindas_aria": "Fase 499: último ensaio antes da Fase 500! Mostre o domínio acumulado.",
    "missoes": [
        {
            "titulo": "Parear cidades e notas em dicionário com zip()",
            "objetivo": "Use print({c: n for c, n in zip(cidades, notas)}) para exibir o mapa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar zip(cidades, notas) em dict comprehension monta o boletim final."]},
                {"titulo": "História e contexto", "paragrafos": ["Associe cada cidade à sua nota."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = ["X", "Y"]\nb = [80, 90]\nprint({x: y for x, y in zip(a, b)})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {c: n for c, n in zip(cidades, notas)} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Boletim montado! Energia atual: {energia}.",
            "dicas": ["Escreva print({c: n for c, n in zip(cidades, notas)})."],
        },
        {
            "titulo": "Calcular a média das notas arredondada em 1 casa",
            "objetivo": "Use print(round(sum(notas) / len(notas), 1)) para exibir a média.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["round(sum(notas) / len(notas), 1) sintetiza o desempenho do ensaio."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média de notas."]},
                {"titulo": "Exemplo neutro", "exemplo": "ns = [80, 90]\nprint(round(sum(ns) / len(ns), 1))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba round(sum(notas) / len(notas), 1) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Média do ensaio calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(round(sum(notas) / len(notas), 1))."],
        },
        {
            "titulo": "Validar aprovação do ensaio com função",
            "objetivo": "Defina uma função que compare media >= corte e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular media >= corte em uma função deixa a regra clara para a fase final."]},
                {"titulo": "História e contexto", "paragrafos": ["Com media = 95.0 e corte = 70.0, confirme a aprovação."]},
                {"titulo": "Exemplo neutro", "exemplo": "def aprovado(v, min_v):\n    return v >= min_v\n\nprint(aprovado(85, 70))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com media e corte e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Ensaio aprovado! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare media >= corte e chame print(...) com o retorno."],
        },
    ],
}
