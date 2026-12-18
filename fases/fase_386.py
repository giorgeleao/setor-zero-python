# -*- coding: utf-8 -*-
"""Fase 386 — Calcular soma ponderada por posição com enumerate()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "blocos": [10, 20, 30]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(i * b for i, b in enumerate(blocos, start=1)) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "blocos": [10, 20, 30]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [i * b for i, b in enumerate(blocos, start=1)] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 386,
    "titulo": "Peso Posicional",
    "conceito_logica": "Multiplicar cada elemento pela sua posição base 1 com enumerate()",
    "boas_vindas_aria": "Fase 386: i * b com start=1 dá peso crescente para os blocos posteriores.",
    "missoes": [
        {
            "titulo": "Calcular soma ponderada pela posição (start=1)",
            "objetivo": "Use print(sum(i * b for i, b in enumerate(blocos, start=1))) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Multiplicar cada bloco pela posição i (1, 2, 3...) e somar gera um acumulado ponderado."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma ponderada de blocos = [10, 20, 30]."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 10]\nprint(sum(i * x for i, x in enumerate(xs, start=1)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(i * b for i, b in enumerate(blocos, start=1)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Soma ponderada calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(i * b for i, b in enumerate(blocos, start=1)))."],
        },
        {
            "titulo": "Listar cada parcela i * b antes da soma",
            "objetivo": "Use print([i * b for i, b in enumerate(blocos, start=1)]) para exibir as parcelas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Inspecionar [i * b for i, b in enumerate(blocos, start=1)] ajuda a auditar cada parcela."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os valores de i * b para cada bloco."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 10]\nprint([i * x for i, x in enumerate(xs, start=1)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [i * b for i, b in enumerate(blocos, start=1)] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Parcelas exibidas! Energia atual: {energia}.",
            "dicas": ["Escreva print([i * b for i, b in enumerate(blocos, start=1)])."],
        },
    ],
}
