# -*- coding: utf-8 -*-
"""Fase 472 — Calcular média descartando o menor valor em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "notas": [10, 80, 90, 100]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina media_sem_min(xs) retornando (sum(xs) - min(xs)) / (len(xs) - 1), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "notas": [10, 80, 90, 100]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba min(notas) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 472,
    "titulo": "Descarte de Piso",
    "conceito_logica": "Remover o menor valor com (sum(xs) - min(xs)) / (len(xs) - 1)",
    "boas_vindas_aria": "Fase 472: media_sem_min() ignora a leitura mais baixa antes de calcular a média.",
    "missoes": [
        {
            "titulo": "Criar media_sem_min(xs) e calcular sobre notas",
            "objetivo": "Defina media_sem_min(xs) retornando (sum(xs) - min(xs)) / (len(xs) - 1), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Subtrair min(xs) da soma e 1 do tamanho calcula a média sem o menor item."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média de notas = [10, 80, 90, 100] sem o menor valor."]},
                {"titulo": "Exemplo neutro", "exemplo": "def msm(vs):\n    return (sum(vs) - min(vs)) / (len(vs) - 1)\n\nprint(msm([5, 50, 70]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina media_sem_min(xs), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média sem piso calculada! Energia atual: {energia}.",
            "dicas": ["Retorne (sum(xs) - min(xs)) / (len(xs) - 1) e chame print(media_sem_min(notas))."],
        },
        {
            "titulo": "Exibir o menor valor descartado com min(notas)",
            "objetivo": "Use print(min(notas)) para exibir o valor descartado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Registrar qual piso foi descartado mantém a auditoria transparente."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o menor valor em notas."]},
                {"titulo": "Exemplo neutro", "exemplo": "vs = [5, 50, 70]\nprint(min(vs))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba min(notas) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Piso descartado exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(min(notas))."],
        },
    ],
}
