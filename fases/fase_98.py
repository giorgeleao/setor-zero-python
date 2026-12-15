# -*- coding: utf-8 -*-
"""Fase 98 — Consolidar várias métricas (total, mínimo, máximo, qtd) em um dicionário."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [20, 50, 40, 90]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte um dicionário de resumo com 'qtd', 'soma', 'min' e 'max' de valores e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [20, 50, 40, 90]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função resumo_lista(nums) que retorne o dicionário de métricas e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 98,
    "titulo": "Painel Estatístico",
    "conceito_logica": "Agrupar múltiplas funções nativas (len, sum, min, max) em um dicionário",
    "boas_vindas_aria": "Fase 98: reunir várias métricas em um dicionário deixa o resumo pronto para qualquer tela.",
    "missoes": [
        {
            "titulo": "Montar dicionário com métricas de valores",
            "objetivo": "Crie um dicionário usando len(valores), sum(valores), min(valores) e max(valores) e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar len(), sum(), min() e max() dentro de um dicionário cria um pacote estatístico completo."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista valores tem [20, 50, 40, 90]. Gere seu resumo estatístico."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = [4, 8, 6]\nres = {"qtd": len(xs), "soma": sum(xs), "min": min(xs), "max": max(xs)}\nprint(res)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte o dicionário de métricas de valores e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Painel estatístico montado! Energia atual: {energia}.",
            "dicas": ["Use len, sum, min e max como valores das chaves do dicionário."],
        },
        {
            "titulo": "Encapsular resumo estatístico em função",
            "objetivo": "Defina resumo_lista(nums) retornando o dicionário de métricas, chame com valores e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Transformar a montagem de um dicionário em função facilita gerar resumos para diferentes listas."]},
                {"titulo": "História e contexto", "paragrafos": ["Crie resumo_lista(nums) e exiba o retorno para valores."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def stats(arr):\n    return {"qtd": len(arr), "soma": sum(arr)}\n\nprint(stats([1, 2, 3]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina resumo_lista(nums), chame com valores e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Função de estatísticas pronta! Energia atual: {energia}.",
            "dicas": ["Use return {...} dentro de def resumo_lista(nums): e chame print(resumo_lista(valores))."],
        },
    ],
}