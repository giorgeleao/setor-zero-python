# -*- coding: utf-8 -*-
"""Fase 372 — Ignorar zeros ao calcular média em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [0, 50, 0, 70]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina media_sem_zero(xs) com nz = [x for x in xs if x != 0], chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [0, 50, 0, 70]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(1 for x in leituras if x == 0) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 372,
    "titulo": "Filtro de Zeros",
    "conceito_logica": "Excluir zeros antes da média e contabilizar leituras nulas",
    "boas_vindas_aria": "Fase 372: media_sem_zero() evita que leituras zeradas puxem a média para baixo.",
    "missoes": [
        {
            "titulo": "Criar media_sem_zero(xs) e calcular sobre leituras",
            "objetivo": "Defina media_sem_zero(xs) com nz = [x for x in xs if x != 0] retornando sum(nz) / len(nz); chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar x != 0 antes de dividir por len(nz) calcula a média apenas das leituras ativas."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média de leituras = [0, 50, 0, 70] ignorando zeros."]},
                {"titulo": "Exemplo neutro", "exemplo": "def med_nz(vs):\n    nz = [v for v in vs if v != 0]\n    return sum(nz) / len(nz)\n\nprint(med_nz([0, 20, 40]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina media_sem_zero(xs), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média sem zeros calculada! Energia atual: {energia}.",
            "dicas": ["Faça nz = [x for x in xs if x != 0], retorne sum(nz) / len(nz) e chame print(media_sem_zero(leituras))."],
        },
        {
            "titulo": "Contar quantos zeros existem em leituras",
            "objetivo": "Use print(sum(1 for x in leituras if x == 0)) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar 1 para cada x == 0 contabiliza quantas leituras nulas ocorreram."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos zeros aparecem em leituras."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [0, 5, 0]\nprint(sum(1 for x in xs if x == 0))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for x in leituras if x == 0) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem de zeros exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for x in leituras if x == 0))."],
        },
    ],
}
