# -*- coding: utf-8 -*-
"""Fase 286 — Agregar valores de tuplas (codigo, pts, ativo) com filtro."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tarefas": [("T1", 20, True), ("T2", 45, False), ("T3", 30, True)],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some pts das tarefas ativas com sum(pts for _, pts, ok in tarefas if ok) e print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tarefas": [("T1", 20, True), ("T2", 45, False), ("T3", 30, True)],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [cod for cod, _, ok in tarefas if ok] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 286,
    "titulo": "Tarefas Ativas",
    "conceito_logica": "Desempacotar tuplas triplas (cod, pts, ok) para somar e listar ativos",
    "boas_vindas_aria": "Fase 286: desempacotar (_, pts, ok) torna o filtro por estado booleano direto e legível.",
    "missoes": [
        {
            "titulo": "Somar pontos das tarefas ativas (ok == True)",
            "objetivo": "Use print(sum(pts for _, pts, ok in tarefas if ok)) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em (_, pts, ok), o filtro if ok soma apenas os pontos das tarefas concluídas ou ativas."]},
                {"titulo": "História e contexto", "paragrafos": ["Some os pontos das tarefas ativas em tarefas = [(\"T1\", 20, True), (\"T2\", 45, False), (\"T3\", 30, True)]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ts = [("A", 5, True), ("B", 9, False)]\nprint(sum(p for _, p, ok in ts if ok))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(pts for _, pts, ok in tarefas if ok) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pontos das tarefas ativas somados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(pts for _, pts, ok in tarefas if ok))."],
        },
        {
            "titulo": "Listar códigos das tarefas ativas (ok == True)",
            "objetivo": "Use print([cod for cod, _, ok in tarefas if ok]) para exibir os códigos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Selecionar cod quando ok é verdadeiro extrai apenas os identificadores ativos."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os códigos das tarefas ativas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ts = [("A", 5, True), ("B", 9, False)]\nprint([c for c, _, ok in ts if ok])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [cod for cod, _, ok in tarefas if ok] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Códigos das tarefas ativas listados! Energia atual: {energia}.",
            "dicas": ["Escreva print([cod for cod, _, ok in tarefas if ok])."],
        },
    ],
}
