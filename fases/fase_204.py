# -*- coding: utf-8 -*-
"""Fase 204 — Criar funções que transformam listas com regra condicional."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [10, 50, 20, 80], "teto": 40}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que limite valores acima de um teto (min(x, teto)) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [10, 50, 20, 80], "teto": 40}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some os valores de valores após aplicar o limite teto (min(x, teto)) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 204,
    "titulo": "Limitador em Função",
    "conceito_logica": "Aplicar limite superior com min(x, teto) dentro de função para listas",
    "boas_vindas_aria": "Fase 204: min(x, teto) corta picos acima do teto sem alterar quem já está abaixo.",
    "missoes": [
        {
            "titulo": "Criar limitar_lista(xs, teto) com min(x, teto)",
            "objetivo": "Defina limitar_lista(xs, teto) retornando [min(x, teto) for x in xs], chame com valores e teto e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar min(x, teto) dentro da compreensão garante que nenhum item ultrapasse teto."]},
                {"titulo": "História e contexto", "paragrafos": ["Limite os itens de valores = [10, 50, 20, 80] para que nenhum passe de teto = 40."]},
                {"titulo": "Exemplo neutro", "exemplo": "def cortar(nums, lim):\n    return [min(n, lim) for n in nums]\n\nprint(cortar([5, 25, 12], 15))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina limitar_lista(xs, teto), chame com valores e teto e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Lista limitada por teto com função! Energia atual: {energia}.",
            "dicas": ["Retorne [min(x, teto) for x in xs] na função e imprima limitar_lista(valores, teto)."],
        },
        {
            "titulo": "Somar valores de valores após limitar por teto",
            "objetivo": "Use print(sum(limitar_lista(valores, teto))) para exibir a soma limitada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar o retorno de limitar_lista(valores, teto) para sum() calcula o total após o corte."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma total de valores considerando teto = 40."]},
                {"titulo": "Exemplo neutro", "exemplo": "def cortar(nums, lim):\n    return [min(n, lim) for n in nums]\n\nprint(sum(cortar([5, 25, 12], 15)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(limitar_lista(valores, teto)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma após limite calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(limitar_lista(valores, teto)))."],
        },
    ],
}
