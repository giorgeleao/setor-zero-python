# -*- coding: utf-8 -*-
"""Fase 418 — Validar intervalo fechado [minimo, maximo] em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 55, "minimo": 10, "maximo": 90}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina na_faixa(v, lo, hi) retornando lo <= v <= hi, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [5, 55, 120], "minimo": 10, "maximo": 90}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [na_faixa(v, minimo, maximo) for v in valores] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 418,
    "titulo": "Validador de Faixa",
    "conceito_logica": "Encapsular lo <= v <= hi em função reutilizável",
    "boas_vindas_aria": "Fase 418: na_faixa() centraliza a regra de intervalo fechado em um único lugar.",
    "missoes": [
        {
            "titulo": "Criar na_faixa(v, lo, hi) e testar valor (55)",
            "objetivo": "Defina na_faixa(v, lo, hi) retornando lo <= v <= hi, chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão lo <= v <= hi retorna True quando v está dentro dos limites inclusivos."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se valor = 55 está entre 10 e 90."]},
                {"titulo": "Exemplo neutro", "exemplo": "def dentro(x, a, b):\n    return a <= x <= b\n\nprint(dentro(12, 10, 20))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina na_faixa(v, lo, hi), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Faixa validada! Energia atual: {energia}.",
            "dicas": ["Retorne lo <= v <= hi e chame print(na_faixa(valor, minimo, maximo))."],
        },
        {
            "titulo": "Avaliar todos os itens de valores com na_faixa()",
            "objetivo": "Use print([na_faixa(v, minimo, maximo) for v in valores]) para exibir os resultados.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar na_faixa() em compreensão classifica um lote inteiro de uma vez."]},
                {"titulo": "História e contexto", "paragrafos": ["Teste valores = [5, 55, 120] contra [10, 90]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def dentro(x, a, b):\n    return a <= x <= b\n\nxs = [1, 15, 30]\nprint([dentro(x, 10, 20) for x in xs])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [na_faixa(v, minimo, maximo) for v in valores] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lote avaliado por na_faixa()! Energia atual: {energia}.",
            "dicas": ["Escreva print([na_faixa(v, minimo, maximo) for v in valores])."],
        },
    ],
}
