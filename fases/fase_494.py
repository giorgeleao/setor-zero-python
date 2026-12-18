# -*- coding: utf-8 -*-
"""Fase 494 — Identificar pendências com diferença de conjuntos -."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "previstas": {"C01", "C02", "C03", "C04"},
        "concluidas": {"C01", "C02", "C03"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(previstas - concluidas) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "previstas": {"C01", "C02", "C03", "C04"},
        "concluidas": {"C01", "C02", "C03"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(previstas - concluidas) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 494,
    "titulo": "Auditoria de Pendências",
    "conceito_logica": "Subtrair conjuntos com '-' para isolar itens ainda não concluídos",
    "boas_vindas_aria": "Fase 494: previstas - concluidas confirma o que falta encerrar.",
    "missoes": [
        {
            "titulo": "Listar em ordem as pendências em previstas - concluidas",
            "objetivo": "Use print(sorted(previstas - concluidas)) para exibir as pendências.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador '-' em conjuntos remove os elementos já concluídos."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os itens que estão em previstas mas não em concluidas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"X"}\nprint(sorted(a - b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(previstas - concluidas) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pendências listadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(previstas - concluidas))."],
        },
        {
            "titulo": "Contar quantas pendências restam",
            "objetivo": "Use print(len(previstas - concluidas)) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre a diferença confirma o saldo pendente."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos itens restam em previstas - concluidas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"X"}\nprint(len(a - b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(previstas - concluidas) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Saldo pendente exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(previstas - concluidas))."],
        },
    ],
}
