# -*- coding: utf-8 -*-
"""Fase 130 — Checkpoint intermediário da Cidade 03."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pares": [("Setor_1", 50), ("Setor_2", 90), ("Setor_3", 70)],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use any(carga >= 80 for _, carga in pares) (ou similar) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pares": [("Setor_1", 50), ("Setor_2", 90), ("Setor_3", 70)],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a soma total das cargas em pares usando sum(c for _, c in pares) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "total": 210, "meta": 180}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que retorne e exiba se total >= meta com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 130,
    "titulo": "Base Operacional 03",
    "conceito_logica": "Integrar desempacotamento, checagem booleana, soma e função",
    "boas_vindas_aria": "Fase 130: checkpoint avançado da Cidade 03! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Verificar se há setor com carga >= 80",
            "objetivo": "Use print(any(carga >= 80 for _, carga in pares)) para verificar o pico.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar desempacotamento com any() verifica rapidamente se algum par atinge o patamar desejado."]},
                {"titulo": "História e contexto", "paragrafos": ["Confira em pares se existe algum setor com carga igual ou superior a 80."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [("A", 10), ("B", 40)]\nprint(any(v >= 30 for _, v in itens))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use any() com carga >= 80 em pares e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Verificação de pico concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(any(carga >= 80 for _, carga in pares))."],
        },
        {
            "titulo": "Somar carga total de pares",
            "objetivo": "Use print(sum(c for _, c in pares)) para exibir a soma de todas as cargas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Desempacotar (_, c) dentro de sum() soma apenas o campo numérico de cada tupla."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o total de carga somando todos os setores em pares."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [("A", 10), ("B", 40)]\nprint(sum(v for _, v in itens))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Some as cargas de pares e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma das cargas exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(c for _, c in pares))."],
        },
        {
            "titulo": "Validar meta operacional com função",
            "objetivo": "Defina uma função que compare total e meta e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular comparações em funções torna o código reutilizável e fácil de manter."]},
                {"titulo": "História e contexto", "paragrafos": ["Com total = 210 e meta = 180, valide se a meta foi atingida."]},
                {"titulo": "Exemplo neutro", "exemplo": "def atingiu(valor, alvo):\n    return valor >= alvo\n\nprint(atingiu(50, 40))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com total e meta e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Base Operacional 03 concluída! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare total e meta e chame print(...) com o retorno."],
        },
    ],
}