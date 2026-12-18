# -*- coding: utf-8 -*-
"""Fase 189 — Escrever funções com múltiplos parâmetros para cálculos de fluxo."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "entrada": 120, "saida": 85}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função saldo(ent, sai) retornando ent - sai, chame com entrada e saida e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "entrada": 120, "saida": 85, "margem": 20}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que verifique se (entrada - saida) >= margem e exiba o booleano com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 189,
    "titulo": "Balanço em Função",
    "conceito_logica": "Receber múltiplos parâmetros em funções para calcular saldo e validar margem",
    "boas_vindas_aria": "Fase 189: funções com parâmetros claros deixam o balanço entre entrada e saída fácil de ler.",
    "missoes": [
        {
            "titulo": "Calcular saldo (entrada - saida) com função saldo(ent, sai)",
            "objetivo": "Defina saldo(ent, sai) retornando ent - sai, chame com entrada e saida e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Declarar dois parâmetros na função — como def saldo(ent, sai): — permite calcular a diferença entre eles."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o saldo de entrada = 120 e saida = 85 por meio de função."]},
                {"titulo": "Exemplo neutro", "exemplo": "def diferenca(a, b):\n    return a - b\n\nprint(diferenca(50, 30))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina saldo(ent, sai), chame com entrada e saida e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Saldo calculado por função! Energia atual: {energia}.",
            "dicas": ["Retorne ent - sai na função e imprima saldo(entrada, saida)."],
        },
        {
            "titulo": "Verificar se o saldo atinge margem mínima com função",
            "objetivo": "Defina margem_ok(ent, sai, min_m) retornando (ent - sai) >= min_m, chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar subtração e comparação em uma função booleana responde direto se o saldo atende ao mínimo."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se (entrada - saida) é maior ou igual a margem = 20."]},
                {"titulo": "Exemplo neutro", "exemplo": "def sobra_ok(a, b, lim):\n    return (a - b) >= lim\n\nprint(sobra_ok(50, 30, 15))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina margem_ok(ent, sai, min_m), chame com entrada, saida, margem e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Margem mínima validada por função! Energia atual: {energia}.",
            "dicas": ["Retorne (ent - sai) >= min_m e chame print(margem_ok(entrada, saida, margem))."],
        },
    ],
}
