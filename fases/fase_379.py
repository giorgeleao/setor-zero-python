# -*- coding: utf-8 -*-
"""Fase 379 — Validar pares paralelos com all() e zip()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "atual": [82, 90, 75],
        "minimo": [70, 80, 60],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique all(a >= m for a, m in zip(atual, minimo)) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "atual": [82, 90, 75],
        "minimo": [70, 80, 60],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [a - m for a, m in zip(atual, minimo)] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 379,
    "titulo": "Validação Paralela",
    "conceito_logica": "Confirmar pisos individuais por canal usando all() e zip()",
    "boas_vindas_aria": "Fase 379: all(a >= m for a, m in zip(atual, minimo)) checa cada canal contra seu próprio piso.",
    "missoes": [
        {
            "titulo": "Validar se todos os canais atendem seu minimo com all() e zip()",
            "objetivo": "Use print(all(a >= m for a, m in zip(atual, minimo))) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar all() com zip(atual, minimo) valida cada canal contra um limite próprio."]},
                {"titulo": "História e contexto", "paragrafos": ["Confira se cada leitura em atual é >= seu respectivo minimo."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 20]\nys = [8, 15]\nprint(all(x >= y for x, y in zip(xs, ys)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba all(a >= m for a, m in zip(atual, minimo)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Canais validados contra seus pisos! Energia atual: {energia}.",
            "dicas": ["Escreva print(all(a >= m for a, m in zip(atual, minimo)))."],
        },
        {
            "titulo": "Calcular margem a - m para cada canal",
            "objetivo": "Use print([a - m for a, m in zip(atual, minimo)]) para exibir as margens.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Calcular a - m em zip(atual, minimo) mostra quanto cada canal sobrou acima do piso."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre a diferença atual - minimo para cada canal."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 20]\nys = [8, 15]\nprint([x - y for x, y in zip(xs, ys)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [a - m for a, m in zip(atual, minimo)] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Margens por canal exibidas! Energia atual: {energia}.",
            "dicas": ["Escreva print([a - m for a, m in zip(atual, minimo)])."],
        },
    ],
}
