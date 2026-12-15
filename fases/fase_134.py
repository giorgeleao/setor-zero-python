# -*- coding: utf-8 -*-
"""Fase 134 — Compor funções simples para resolver etapas maiores."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 40}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina duas funções (ex.: dobrar e somar_dez) e use o resultado de uma na outra exibindo com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [10, 20, 30]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que calcule o total e outra que aplique um fator, chame com leituras e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 134,
    "titulo": "Encadeamento de Funções",
    "conceito_logica": "Dividir lógica em funções pequenas e encadear o retorno de uma na outra",
    "boas_vindas_aria": "Fase 134: funções curtas e focadas são fáceis de testar e combinar.",
    "missoes": [
        {
            "titulo": "Encadear duas funções numéricas simples",
            "objetivo": "Defina dobrar(x) e somar_dez(x), aplique ambas a valor e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar o retorno de uma função como entrada para outra compõe transformações em etapas claras."]},
                {"titulo": "História e contexto", "paragrafos": ["Com valor = 40, dobre o valor e depois some 10 usando funções."]},
                {"titulo": "Exemplo neutro", "exemplo": "def triplo(n):\n    return n * 3\n\ndef mais_cinco(n):\n    return n + 5\n\nprint(mais_cinco(triplo(4)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina dobrar(x) e somar_dez(x), encadeie em valor e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Funções encadeadas com sucesso! Energia atual: {energia}.",
            "dicas": ["Chame somar_dez(dobrar(valor)) dentro de print()."],
        },
        {
            "titulo": "Combinar soma de lista com função de fator",
            "objetivo": "Defina total_lista(xs) e aplicar_fator(val, fator=2), chame com leituras e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Separar agregação (sum) e ajuste (fator) mantém cada responsabilidade isolada."]},
                {"titulo": "História e contexto", "paragrafos": ["Some leituras = [10, 20, 30] e aplique fator 2 por meio de funções."]},
                {"titulo": "Exemplo neutro", "exemplo": "def soma_all(seq):\n    return sum(seq)\n\ndef escala(v, k=3):\n    return v * k\n\nprint(escala(soma_all([2, 3])))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina as duas funções, aplique a leituras e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Composição com lista concluída! Energia atual: {energia}.",
            "dicas": ["Chame aplicar_fator(total_lista(leituras), 2) dentro de print()."],
        },
    ],
}