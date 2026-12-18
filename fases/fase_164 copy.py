# -*- coding: utf-8 -*-
"""Fase 164 — Combinar duas listas e ordenar o resultado final."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "lista_a": [30, 10],
        "lista_b": [40, 20],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Combine lista_a e lista_b (lista_a + lista_b) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "lista_a": [30, 10],
        "lista_b": [40, 20],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Combine lista_a e lista_b e ordene com sorted(lista_a + lista_b) exibindo com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 164,
    "titulo": "Fusão Ordenada",
    "conceito_logica": "Concatenar listas com + e ordenar o conjunto resultante com sorted()",
    "boas_vindas_aria": "Fase 164: juntar duas listas com + e ordenar com sorted() unifica leituras em sequência.",
    "missoes": [
        {
            "titulo": "Juntar lista_a e lista_b com o operador +",
            "objetivo": "Use print(lista_a + lista_b) para exibir a concatenação das listas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador + entre duas listas gera uma nova lista contendo todos os itens da primeira seguidos pelos da segunda."]},
                {"titulo": "História e contexto", "paragrafos": ["Junte lista_a = [30, 10] com lista_b = [40, 20]."]},
                {"titulo": "Exemplo neutro", "exemplo": "p1 = [2, 5]\np2 = [1, 4]\nprint(p1 + p2)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba lista_a + lista_b usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Listas concatenadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(lista_a + lista_b)."],
        },
        {
            "titulo": "Exibir a junção de lista_a e lista_b em ordem crescente",
            "objetivo": "Use print(sorted(lista_a + lista_b)) para exibir os valores ordenados.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar lista_a + lista_b dentro de sorted() une e ordena em uma única expressão."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre todos os valores de lista_a e lista_b em ordem crescente."]},
                {"titulo": "Exemplo neutro", "exemplo": "p1 = [2, 5]\np2 = [1, 4]\nprint(sorted(p1 + p2))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(lista_a + lista_b) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista combinada e ordenada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(lista_a + lista_b))."],
        },
    ],
}
