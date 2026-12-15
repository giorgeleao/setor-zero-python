# -*- coding: utf-8 -*-
"""Fase 145 — Criar função parametrizada para filtrar listas por limiar."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [25, 80, 45, 95, 60], "corte": 50}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que filtre valores acima de um limiar, chame com valores e corte e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [25, 80, 45, 95, 60], "corte": 50}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a quantidade de itens filtrados acima de corte usando len(...) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 145,
    "titulo": "Filtro Parametrizado",
    "conceito_logica": "Passar limiar como parâmetro em função de filtragem",
    "boas_vindas_aria": "Fase 145: receber o limiar como parâmetro permite reutilizar a mesma função para vários cortes.",
    "missoes": [
        {
            "titulo": "Definir filtrar_acima(lista, limiar) e exibir filtrados",
            "objetivo": "Defina filtrar_acima(lista, limiar) retornando [x for x in lista if x > limiar], chame com valores e corte e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Receber limiar como parâmetro evita escrever uma função diferente para cada valor de corte."]},
                {"titulo": "História e contexto", "paragrafos": ["Filtre valores = [25, 80, 45, 95, 60] mantendo apenas itens maiores que corte = 50."]},
                {"titulo": "Exemplo neutro", "exemplo": "def maiores_que(xs, minimo):\n    return [n for n in xs if n > minimo]\n\nprint(maiores_que([10, 30, 20], 15))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina filtrar_acima(lista, limiar), chame com valores e corte e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Filtro parametrizado executado! Energia atual: {energia}.",
            "dicas": ["Retorne [x for x in lista if x > limiar] na função e imprima a chamada."],
        },
        {
            "titulo": "Contar quantos itens superaram o corte",
            "objetivo": "Use sua função filtrar_acima(valores, corte) e exiba len(...) com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() ao retorno da função de filtro informa quantos itens passaram no teste."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre quantos valores de valores ficaram acima de corte = 50."]},
                {"titulo": "Exemplo neutro", "exemplo": "def maiores_que(xs, minimo):\n    return [n for n in xs if n > minimo]\n\nprint(len(maiores_que([10, 30, 20], 15)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(filtrar_acima(valores, corte)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de itens acima do corte exibida! Energia atual: {energia}.",
            "dicas": ["Passe filtrar_acima(valores, corte) dentro de len(...) e print(...)."],
        },
    ],
}