# -*- coding: utf-8 -*-
"""Fase 298 — Calcular soma ponderada por posição com enumerate(..., start=1)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "pesos_base": [10, 20, 30]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule [i * v for i, v in enumerate(pesos_base, start=1)] e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "pesos_base": [10, 20, 30]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule sum(i * v for i, v in enumerate(pesos_base, start=1)) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 298,
    "titulo": "Peso Posicional",
    "conceito_logica": "Multiplicar valores pelo peso da posição (start=1) e somar resultados",
    "boas_vindas_aria": "Fase 298: enumerate(..., start=1) dá peso crescente para cada posição da sequência.",
    "missoes": [
        {
            "titulo": "Calcular lista ponderada i * v com enumerate(pesos_base, start=1)",
            "objetivo": "Use print([i * v for i, v in enumerate(pesos_base, start=1)]) para exibir os valores.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Multiplicar i * v com start=1 aplica peso 1 ao primeiro item, 2 ao segundo e 3 ao terceiro."]},
                {"titulo": "História e contexto", "paragrafos": ["Pondere pesos_base = [10, 20, 30] pela posição iniciando em 1."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [2, 4]\nprint([i * v for i, v in enumerate(xs, start=1)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [i * v for i, v in enumerate(pesos_base, start=1)] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Lista ponderada por posição calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print([i * v for i, v in enumerate(pesos_base, start=1)])."],
        },
        {
            "titulo": "Somar valores ponderados i * v com sum()",
            "objetivo": "Use print(sum(i * v for i, v in enumerate(pesos_base, start=1))) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar i * v consolida o score ponderado da sequência em um único número."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma ponderada de pesos_base."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [2, 4]\nprint(sum(i * v for i, v in enumerate(xs, start=1)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(i * v for i, v in enumerate(pesos_base, start=1)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma ponderada concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(i * v for i, v in enumerate(pesos_base, start=1)))."],
        },
    ],
}
