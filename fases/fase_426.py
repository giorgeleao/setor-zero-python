# -*- coding: utf-8 -*-
"""Fase 426 — Somar séries paralelas elemento a elemento com zip()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "base": [10, 20, 30],
        "bonus": [5, 10, 15],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [a + b for a, b in zip(base, bonus)] com print()."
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
        return "Exiba sum(a + b for a, b in zip(base, bonus)) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 426,
    "titulo": "Soma Paralela",
    "conceito_logica": "Combinar duas listas com zip() para somar pares correspondentes",
    "boas_vindas_aria": "Fase 426: zip(base, bonus) soma cada canal com seu respectivo bônus.",
    "missoes": [
        {
            "titulo": "Somar base e bonus posição por posição",
            "objetivo": "Use print([a + b for a, b in zip(base, bonus)]) para exibir os totais por canal.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em zip(base, bonus), cada par (a, b) soma o canal base ao bônus correspondente."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma elemento a elemento de base e bonus."]},
                {"titulo": "Exemplo neutro", "exemplo": "x = [1, 2]\ny = [3, 4]\nprint([a + b for a, b in zip(x, y)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [a + b for a, b in zip(base, bonus)] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Somas por canal exibidas! Energia atual: {energia}.",
            "dicas": ["Escreva print([a + b for a, b in zip(base, bonus)])."],
        },
        {
            "titulo": "Calcular o somatório geral de base + bonus",
            "objetivo": "Use print(sum(a + b for a, b in zip(base, bonus))) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar a + b dentro de sum() consolida o total combinado sem criar lista extra."]},
                {"titulo": "História e contexto", "paragrafos": ["Some todos os valores combinados de base e bonus."]},
                {"titulo": "Exemplo neutro", "exemplo": "x = [1, 2]\ny = [3, 4]\nprint(sum(a + b for a, b in zip(x, y)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(a + b for a, b in zip(base, bonus)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Somatório geral calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(a + b for a, b in zip(base, bonus)))."],
        },
    ],
}
