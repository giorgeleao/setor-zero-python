# -*- coding: utf-8 -*-
"""Fase 234 — Escrever funções de filtragem por limiar mínimo."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": [10, 45, 25, 70, 5], "minimo": 30}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina filtrar_acima(xs, lim) retornando [x for x in xs if x >= lim], chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": [10, 45, 25, 70, 5], "minimo": 30}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use len(filtrar_acima(sinais, minimo)) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 234,
    "titulo": "Filtro Reutilizável",
    "conceito_logica": "Criar função parametrizada para filtrar valores acima de um limiar",
    "boas_vindas_aria": "Fase 234: parametrizar o limiar dentro da função permite reutilizar o mesmo filtro em vários cenários.",
    "missoes": [
        {
            "titulo": "Criar filtrar_acima(xs, lim) e aplicar em sinais e minimo (30)",
            "objetivo": "Defina filtrar_acima(xs, lim) retornando [x for x in xs if x >= lim], chame com sinais e minimo e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Receber xs e lim como parâmetros permite filtrar qualquer lista conforme o limiar informado."]},
                {"titulo": "História e contexto", "paragrafos": ["Filtre os valores de sinais = [10, 45, 25, 70, 5] maiores ou iguais a minimo = 30."]},
                {"titulo": "Exemplo neutro", "exemplo": "def acima_de(nums, corte):\n    return [n for n in nums if n >= corte]\n\nprint(acima_de([4, 15, 9], 10))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina filtrar_acima(xs, lim), chame com sinais e minimo e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Filtro por limiar executado via função! Energia atual: {energia}.",
            "dicas": ["Retorne [x for x in xs if x >= lim] e imprima filtrar_acima(sinais, minimo)."],
        },
        {
            "titulo": "Contar quantos itens passam em filtrar_acima(sinais, minimo)",
            "objetivo": "Use print(len(filtrar_acima(sinais, minimo))) para exibir a quantidade.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre o retorno de filtrar_acima(sinais, minimo) informa quantos itens passaram."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantos sinais atingem minimo = 30."]},
                {"titulo": "Exemplo neutro", "exemplo": "def acima_de(nums, corte):\n    return [n for n in nums if n >= corte]\n\nprint(len(acima_de([4, 15, 9], 10)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(filtrar_acima(sinais, minimo)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de sinais filtrados exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(filtrar_acima(sinais, minimo)))."],
        },
    ],
}
