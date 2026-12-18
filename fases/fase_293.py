# -*- coding: utf-8 -*-
"""Fase 293 — Contar elementos acima de um limiar por meio de função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [20, 75, 40, 90, 60], "limiar": 60}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina contar_acima(xs, lim) retornando sum(1 for x in xs if x >= lim), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [20, 75, 40, 90, 60], "limiar": 60}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique contar_acima(leituras, limiar) >= 2 e exiba True ou False com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 293,
    "titulo": "Contador por Limiar",
    "conceito_logica": "Encapsular contagem condicional em função e validar quorum",
    "boas_vindas_aria": "Fase 293: contar_acima() mede quantos sensores atingiram o limiar antes de aprovar o lote.",
    "missoes": [
        {
            "titulo": "Criar contar_acima(xs, lim) e aplicar em leituras e limiar (60)",
            "objetivo": "Defina contar_acima(xs, lim) retornando sum(1 for x in xs if x >= lim), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão sum(1 for x in xs if x >= lim) dentro de contar_acima() conta quantos itens passam do corte."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantas leituras em [20, 75, 40, 90, 60] são >= limiar = 60."]},
                {"titulo": "Exemplo neutro", "exemplo": "def qtd_acima(nums, corte):\n    return sum(1 for n in nums if n >= corte)\n\nprint(qtd_acima([10, 25, 30], 20))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina contar_acima(xs, lim), chame com leituras e limiar e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Contagem por limiar executada! Energia atual: {energia}.",
            "dicas": ["Retorne sum(1 for x in xs if x >= lim) e chame print(contar_acima(leituras, limiar))."],
        },
        {
            "titulo": "Verificar se contar_acima(leituras, limiar) >= 2",
            "objetivo": "Use print(contar_acima(leituras, limiar) >= 2) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar o retorno de contar_acima() com um quórum mínimo valida se o lote tem cobertura suficiente."]},
                {"titulo": "História e contexto", "paragrafos": ["Confira se há pelo menos 2 leituras acima do limiar."]},
                {"titulo": "Exemplo neutro", "exemplo": "def qtd_acima(nums, corte):\n    return sum(1 for n in nums if n >= corte)\n\nprint(qtd_acima([10, 25, 30], 20) >= 2)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba contar_acima(leituras, limiar) >= 2 usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quórum de leituras validado! Energia atual: {energia}.",
            "dicas": ["Escreva print(contar_acima(leituras, limiar) >= 2)."],
        },
    ],
}
