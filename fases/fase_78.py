# -*- coding: utf-8 -*-
"""Fase 78 — Cidade 02: Malha Conectada | Conceito: atualizar estado apenas quando surgir alerta."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    estado_rede = env.get("estado_rede")
    if tem_if and isinstance(estado_rede, str) and len(estado_rede.strip()) > 0:
        return None
    if not tem_if:
        return "Use uma condição if para atualizar estado_rede quando ocorrer o evento."
    return "A variável estado_rede precisa existir e conter um texto."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 78,
    "titulo": "Atualização de Estado por Evento",
    "conceito_logica": "Sobrescrita condicional de variável de estado",
    "boas_vindas_aria": "Na Fase 78 você começa com um estado padrão e só troca esse estado se uma condição acontecer.",
    "missoes": [
        {
            "titulo": "Atualizar estado_rede com if",
            "objetivo": "Defina estado_rede inicialmente, use if para alterar quando necessário e mantenha texto.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Estado padrão e troca",
                    "paragrafos": [
                        "É comum iniciar uma variável com um valor padrão (ex.: 'normal') e alterá-la apenas se algo mudar.",
                        "Se a condição do if for falsa, o valor inicial permanece.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie estado_rede, aplique um if que possa atualizá-la e garanta que ela tenha um texto.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Condição", "Use pelo menos um bloco if."],
                ["Variável", "estado_rede deve ser texto não vazio."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Estado da rede atualizado com segurança! Energia atual: {energia}.",
            "dicas": [
                'Comece com estado_rede = "normal" e carga = 90.',
                'Use if carga >= 80: estado_rede = "pico".',
                "Se a condição for verdadeira, estado_rede muda para 'pico'.",
            ],
        }
    ],
}