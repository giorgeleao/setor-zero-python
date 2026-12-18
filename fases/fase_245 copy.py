# -*- coding: utf-8 -*-
"""Fase 245 — Gerar somas parciais pareando duas listas com zip()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "base": [10, 20, 30],
        "bonus": [5, 10, 15],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie [a + b for a, b in zip(base, bonus)] e exiba a lista com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "base": [10, 20, 30],
        "bonus": [5, 10, 15],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba o maior valor de [a + b for a, b in zip(base, bonus)] com max(...) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 245,
    "titulo": "Soma Pareada",
    "conceito_logica": "Somar elementos posição a posição com zip() e extrair o maior total",
    "boas_vindas_aria": "Fase 245: zip(base, bonus) soma cada par de posições sem precisar gerenciar índices na mão.",
    "missoes": [
        {
            "titulo": "Gerar lista de somas [a + b for a, b in zip(base, bonus)]",
            "objetivo": "Use print([a + b for a, b in zip(base, bonus)]) para exibir as somas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A compreensão [a + b for a, b in zip(base, bonus)] soma os elementos correspondentes de cada lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Some cada elemento de base = [10, 20, 30] com o correspondente em bonus = [5, 10, 15]."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [1, 2, 3]\nys = [4, 5, 6]\nprint([x + y for x, y in zip(xs, ys)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [a + b for a, b in zip(base, bonus)] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Somas pareadas geradas com zip()! Energia atual: {energia}.",
            "dicas": ["Escreva print([a + b for a, b in zip(base, bonus)])."],
        },
        {
            "titulo": "Exibir o maior valor de [a + b for a, b in zip(base, bonus)]",
            "objetivo": "Use print(max(a + b for a, b in zip(base, bonus))) para exibir o maior total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar a expressão geradora para max() encontra o maior valor combinado sem criar lista intermediária."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o maior valor entre as somas a + b de base e bonus."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [1, 2, 3]\nys = [4, 5, 6]\nprint(max(x + y for x, y in zip(xs, ys)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(a + b for a, b in zip(base, bonus)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Maior soma pareada exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(a + b for a, b in zip(base, bonus)))."],
        },
    ],
}
