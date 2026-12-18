# -*- coding: utf-8 -*-
"""Fase 325 — Validar faixas numéricas fechadas dentro de função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 75, "min_v": 50, "max_v": 90}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina na_faixa(v, lo, hi) retornando lo <= v <= hi, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [40, 75, 95, 60], "min_v": 50, "max_v": 90}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [v for v in valores if na_faixa(v, min_v, max_v)] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 325,
    "titulo": "Faixa Segura",
    "conceito_logica": "Encapsular comparação encadeada lo <= v <= hi em função reutilizável",
    "boas_vindas_aria": "Fase 325: na_faixa() valida intervalos fechados com leitura direta.",
    "missoes": [
        {
            "titulo": "Criar na_faixa(v, lo, hi) e testar valor (75)",
            "objetivo": "Defina na_faixa(v, lo, hi) retornando lo <= v <= hi, chame com valor, min_v, max_v e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A comparação encadeada lo <= v <= hi verifica se v está entre lo e hi, incluindo as bordas."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se valor = 75 está entre min_v = 50 e max_v = 90."]},
                {"titulo": "Exemplo neutro", "exemplo": "def entre(n, a, b):\n    return a <= n <= b\n\nprint(entre(15, 10, 20))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina na_faixa(v, lo, hi), chame com valor, min_v, max_v e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Faixa validada por função! Energia atual: {energia}.",
            "dicas": ["Retorne lo <= v <= hi e chame print(na_faixa(valor, min_v, max_v))."],
        },
        {
            "titulo": "Filtrar valores dentro de [min_v, max_v] com na_faixa()",
            "objetivo": "Use print([v for v in valores if na_faixa(v, min_v, max_v)]) para exibir os valores válidos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Reutilizar na_faixa() na cláusula if de uma compreensão filtra o lote inteiro."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione de valores = [40, 75, 95, 60] os que estão entre 50 e 90."]},
                {"titulo": "Exemplo neutro", "exemplo": "def entre(n, a, b):\n    return a <= n <= b\n\nxs = [5, 15, 25]\nprint([x for x in xs if entre(x, 10, 20)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [v for v in valores if na_faixa(v, min_v, max_v)] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Valores na faixa filtrados! Energia atual: {energia}.",
            "dicas": ["Escreva print([v for v in valores if na_faixa(v, min_v, max_v)])."],
        },
    ],
}
