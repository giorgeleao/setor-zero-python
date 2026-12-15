# -*- coding: utf-8 -*-
"""Fase 105 — Escrever decisões compactas com operador ternário."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "carga": 85}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use uma expressão condicional ternária (ex.: 'Alta' if carga >= 80 else 'Normal') e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [10, 85, 40, 95]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Transforme valores usando ternário dentro de list comprehension e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 105,
    "titulo": "Decisão em Linha",
    "conceito_logica": "Aplicar operador ternário (valor_true if condicao else valor_false)",
    "boas_vindas_aria": "Fase 105: o operador ternário escolhe entre dois valores em uma única expressão.",
    "missoes": [
        {
            "titulo": "Definir rótulo de carga com ternário",
            "objetivo": "Use status = \"Alta\" if carga >= 80 else \"Normal\" e exiba status com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão A if condicao else B devolve A quando a condição é verdadeira e B quando é falsa."]},
                {"titulo": "História e contexto", "paragrafos": ["Avalie carga = 85 com uma decisão compacta."]},
                {"titulo": "Exemplo neutro", "exemplo": 'temp = 35\nmodo = "Quente" if temp > 30 else "Ok"\nprint(modo)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use o operador ternário para classificar carga e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Decisão ternária executada! Energia atual: {energia}.",
            "dicas": ["Coloque o resultado verdadeiro antes do if e o alternativo depois do else."],
        },
        {
            "titulo": "Rotular toda a lista valores com ternário",
            "objetivo": "Use [\"Alta\" if v >= 80 else \"Normal\" for v in valores] e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar ternário antes do for em uma list comprehension transforma cada item em uma classificação."]},
                {"titulo": "História e contexto", "paragrafos": ["Classifique cada leitura de valores = [10, 85, 40, 95]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nums = [2, 12]\nprint(["Par" if n % 2 == 0 else "Impar" for n in nums])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Transforme valores com ternário em list comprehension e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista rotulada com ternário! Energia atual: {energia}.",
            "dicas": ["Escreva [\"Alta\" if v >= 80 else \"Normal\" for v in valores] dentro de print()."],
        },
    ],
}