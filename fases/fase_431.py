# -*- coding: utf-8 -*-
"""Fase 431 — Montar resumo textual de códigos válidos com ' | '.join()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "registros": [("N1", True), ("N2", False), ("N3", True)],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba ' | '.join(cod for cod, ok in registros if ok) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "registros": [("N1", True), ("N2", False), ("N3", True)],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(1 for _, ok in registros if ok) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 431,
    "titulo": "Faixa de Auditoria",
    "conceito_logica": "Filtrar tuplas e unir códigos válidos em string com .join()",
    "boas_vindas_aria": "Fase 431: ' | '.join() monta uma barra limpa apenas com os nodos ativos.",
    "missoes": [
        {
            "titulo": "Unir os códigos com ok == True usando ' | '.join()",
            "objetivo": "Use print(\" | \".join(cod for cod, ok in registros if ok)) para exibir a barra.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar uma expressão geradora filtrada para .join() evita criar listas intermediárias."]},
                {"titulo": "História e contexto", "paragrafos": ["Junte apenas os códigos de registros que possuem ok == True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [("A", True), ("B", False), ("C", True)]\nprint(" | ".join(k for k, ok in ls if ok))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \" | \".join(cod for cod, ok in registros if ok) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Barra de auditoria exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(\" | \".join(cod for cod, ok in registros if ok))."],
        },
        {
            "titulo": "Contar quantos registros possuem ok == True",
            "objetivo": "Use print(sum(1 for _, ok in registros if ok)) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar 1 para cada ok verdadeiro contabiliza os nodos aprovados."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos itens de registros estão ativos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [("A", True), ("B", False)]\nprint(sum(1 for _, ok in ls if ok))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for _, ok in registros if ok) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de ativos contabilizado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for _, ok in registros if ok))."],
        },
    ],
}
