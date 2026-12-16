# -*- coding: utf-8 -*-
"""Fase 185 — Criar funções de ajuste percentual e aplicar em listas."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 200, "pct": 15}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que calcule valor * (1 + pct / 100) (ou similar), chame com valor e pct e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "custos": [100, 200], "pct": 15}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Aplique sua função de ajuste a cada item de custos com list comprehension e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 185,
    "titulo": "Ajuste Percentual",
    "conceito_logica": "Encapsular cálculo de acréscimo percentual em função e reutilizar em listas",
    "boas_vindas_aria": "Fase 185: centralizar o ajuste percentual em uma função evita repetir fórmulas em cada cálculo.",
    "missoes": [
        {
            "titulo": "Definir ajustar_pct(val, pct) e calcular para valor",
            "objetivo": "Defina ajustar_pct(val, pct) retornando val * (1 + pct / 100), chame com valor e pct e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Multiplicar val por (1 + pct / 100) aplica um acréscimo percentual direto."]},
                {"titulo": "História e contexto", "paragrafos": ["Aplique pct = 15% sobre valor = 200 usando uma função."]},
                {"titulo": "Exemplo neutro", "exemplo": "def acrescer(x, p):\n    return x * (1 + p / 100)\n\nprint(acrescer(100, 10))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina ajustar_pct(val, pct), chame com valor e pct e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ajuste percentual calculado por função! Energia atual: {energia}.",
            "dicas": ["Retorne val * (1 + pct / 100) na função e imprima ajustar_pct(valor, pct)."],
        },
        {
            "titulo": "Aplicar ajustar_pct(c, pct) a todos os itens de custos",
            "objetivo": "Use print([ajustar_pct(c, pct) for c in custos]) para exibir os custos ajustados.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Chamar uma função personalizada dentro de uma list comprehension transforma todos os elementos da lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Aplique o ajuste de pct = 15% em cada item de custos = [100, 200]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def acrescer(x, p):\n    return x * (1 + p / 100)\n\nbase = [50, 80]\nprint([acrescer(v, 10) for v in base])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [ajustar_pct(c, pct) for c in custos] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista de custos ajustada com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print([ajustar_pct(c, pct) for c in custos])."],
        },
    ],
}
