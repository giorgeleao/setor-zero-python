# -*- coding: utf-8 -*-
"""Fase 93 — Limpar textos antes de contar ou agrupar em dicionários."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "tags": [" norte ", "NORTE", " sul", "Norte "]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Padronize os itens de tags com .strip().lower() (ou .upper()) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "tags": [" norte ", "NORTE", " sul", "Norte "]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte as ocorrências padronizadas em um dicionário e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 93,
    "titulo": "Padronização de Rótulos",
    "conceito_logica": "Normalizar textos com .strip() e .lower() antes de agrupar ou contar",
    "boas_vindas_aria": "Fase 93: limpar espaços e maiúsculas/minúsculas antes de contar evita duplicar categorias.",
    "missoes": [
        {
            "titulo": "Limpar e padronizar rótulos de tags",
            "objetivo": "Use [t.strip().lower() for t in tags] e exiba a lista padronizada com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Normalizar strings com .strip().lower() unifica variações como \" norte \" e \"NORTE\" no mesmo formato."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista tags contém [\" norte \", \"NORTE\", \" sul\", \"Norte \"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'raw = [" A ", "a", "B "]\nprint([x.strip().lower() for x in raw])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Padronize os textos de tags com .strip().lower() e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Rótulos padronizados! Energia atual: {energia}.",
            "dicas": ["Use t.strip().lower() dentro da list comprehension e chame print()."],
        },
        {
            "titulo": "Contar rótulos após normalização",
            "objetivo": "Conte em um dicionário quantas vezes cada rótulo padronizado aparece e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar .strip().lower() antes de atualizar o dicionário de contagem agrupa rótulos equivalentes corretamente."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantas ocorrências de \"norte\" e \"sul\" existem em tags após limpar."]},
                {"titulo": "Exemplo neutro", "exemplo": 'raw = [" X ", "x", "Y "]\ncont = {}\nfor r in raw:\n    chave = r.strip().lower()\n    cont[chave] = cont.get(chave, 0) + 1\nprint(cont)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Agrupe e conte os rótulos normalizados de tags e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem normalizada concluída! Energia atual: {energia}.",
            "dicas": ["Normalize com .strip().lower() antes de usar como chave no dicionário."],
        },
    ],
}