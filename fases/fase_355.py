# -*- coding: utf-8 -*-
"""Fase 355 — Filtrar chaves de dicionário por valor mínimo em função."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "niveis": {"N1": 88, "N2": 45, "N3": 92},
        "limiar": 80,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina chaves_acima(d, lim) retornando [k for k, v in d.items() if v >= lim], chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "niveis": {"N1": 88, "N2": 45, "N3": 92},
        "limiar": 80,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(chaves_acima(niveis, limiar)) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 355,
    "titulo": "Chaves em Alta",
    "conceito_logica": "Extrair chaves de dicionário que superam limiar usando função reutilizável",
    "boas_vindas_aria": "Fase 355: chaves_acima() lista os identificadores que passaram no limiar.",
    "missoes": [
        {
            "titulo": "Criar chaves_acima(d, lim) e aplicar em niveis",
            "objetivo": "Defina chaves_acima(d, lim) retornando [k for k, v in d.items() if v >= lim], chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Iterar d.items() com if v >= lim seleciona apenas as chaves com valor adequado."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste as chaves de niveis com valor >= limiar (80)."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def acima(m, lim):\n    return [k for k, v in m.items() if v >= lim]\n\nprint(acima({"A": 90, "B": 30}, 50))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina chaves_acima(d, lim), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Chaves em alta filtradas! Energia atual: {energia}.",
            "dicas": ["Retorne [k for k, v in d.items() if v >= lim] e chame print(chaves_acima(niveis, limiar))."],
        },
        {
            "titulo": "Exibir chaves_acima(niveis, limiar) em ordem alfabética",
            "objetivo": "Use print(sorted(chaves_acima(niveis, limiar))) para exibir as chaves ordenadas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar sorted() garante ordem previsível independentemente da inserção no dicionário."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre as chaves acima de 80 em ordem alfabética."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def acima(m, lim):\n    return [k for k, v in m.items() if v >= lim]\n\nprint(sorted(acima({"B": 90, "A": 85}, 50)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(chaves_acima(niveis, limiar)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Chaves em alta ordenadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(chaves_acima(niveis, limiar)))."],
        },
    ],
}
