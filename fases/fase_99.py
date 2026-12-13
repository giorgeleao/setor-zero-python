# -*- coding: utf-8 -*-
"""Fase 99 — Cidade 02: Malha Conectada | Conceito: guarda condicional (if) antes de laço while."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    ciclos = env.get("ciclos_seguros")
    if tem_if and tem_while and isinstance(ciclos, int) and not isinstance(ciclos, bool) and ciclos >= 3:
        return None
    if not (tem_if and tem_while):
        return "Use uma condição if junto com um laço while para controlar ciclos_seguros."
    return "A variável ciclos_seguros deve ser inteira e >= 3."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 99,
    "titulo": "Guarda Condicional com while",
    "conceito_logica": "Combinação de condição if com repetição while",
    "boas_vindas_aria": "Na Fase 99 você usa if junto com while para garantir que a repetição só rode em condição segura.",
    "missoes": [
        {
            "titulo": "Executar ciclos_seguros com if e while",
            "objetivo": "Use if e while no código e deixe ciclos_seguros >= 3.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Guarda antes de repetir",
                    "paragrafos": [
                        "Verificar condições antes de entrar em um laço ajuda a evitar execuções indevidas.",
                        "Combinar if e while dá mais controle sobre quando e como o loop avança.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina permissão = 1, ciclos_seguros = 0, use if e while e termine com ciclos_seguros >= 3.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Inclua if e while."],
                ["Contador", "ciclos_seguros deve ser inteiro >= 3."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Guarda condicional verificada com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Crie permissao = 1 e ciclos_seguros = 0.",
                "Use if permissao == 1: e dentro um while ciclos_seguros < 4:.",
                "Dentro do while, faça ciclos_seguros += 1.",
            ],
        }
    ],
}