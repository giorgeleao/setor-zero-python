# -*- coding: utf-8 -*-
"""Fase 79 — Aplicar funções auxiliares em sequências de dados."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "celsius": [0, 20, 30]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função de conversão de temperatura e aplique em celsius exibindo com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "celsius": [0, 20, 30]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use list comprehension chamando sua função para cada valor de celsius e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 79,
    "titulo": "Conversor em Lote",
    "conceito_logica": "Combinar função auxiliar com list comprehension para transformar listas",
    "boas_vindas_aria": "Fase 79: chamar uma função dentro de uma list comprehension transforma listas inteiras com clareza.",
    "missoes": [
        {
            "titulo": "Criar função para converter Celsius em Fahrenheit",
            "objetivo": "Defina para_f(c) retornando c * 1.8 + 32, teste com um valor e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Escrever uma fórmula dentro de uma função evita repetir cálculos complexos em vários lugares."]},
                {"titulo": "História e contexto", "paragrafos": ["A fórmula de conversão de Celsius para Fahrenheit é c * 1.8 + 32."]},
                {"titulo": "Exemplo neutro", "exemplo": "def para_kelvin(c):\n    return c + 273.15\n\nprint(para_kelvin(25))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função para_f(c), chame-a e imprima o resultado com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Função de conversão criada! Energia atual: {energia}.",
            "dicas": ["Use return c * 1.8 + 32 dentro de def para_f(c):."],
        },
        {
            "titulo": "Converter toda a lista celsius com list comprehension",
            "objetivo": "Use [para_f(t) for t in celsius] e exiba a nova lista com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão [func(x) for x in lista] gera uma nova lista aplicando func a cada elemento."]},
                {"titulo": "História e contexto", "paragrafos": ["Converta todas as temperaturas de celsius = [0, 20, 30] para Fahrenheit."]},
                {"titulo": "Exemplo neutro", "exemplo": "def dobrar(n):\n    return n * 2\n\nvals = [1, 2, 3]\nprint([dobrar(v) for v in vals])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Aplique para_f em cada item de celsius e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista convertida em lote! Energia atual: {energia}.",
            "dicas": ["Escreva print([para_f(t) for t in celsius])."],
        },
    ],
}