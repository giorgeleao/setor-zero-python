# -*- coding: utf-8 -*-
"""Fase 55 — Cidade 02: Malha Conectada | Conceito: saída com print() e junção de textos."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    usou_print = any(
        isinstance(no, ast.Expr)
        and isinstance(no.value, ast.Call)
        and isinstance(no.value.func, ast.Name)
        and no.value.func.id == "print"
        for no in ast.walk(arvore)
    )
    if usou_print and len(saida.strip()) >= 5:
        return None
    return "Use print(...) para exibir uma mensagem clara na saída do programa."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 55,
    "titulo": "Relatório no Terminal (print)",
    "conceito_logica": "Exibição de saída com print() e concatenação de strings",
    "boas_vindas_aria": "Na Fase 55 você usa print() para emitir mensagens visíveis no console do jogo.",
    "missoes": [
        {
            "titulo": "Emitir relatório da malha",
            "objetivo": "Use print() para mostrar uma mensagem com pelo menos 5 caracteres.",
            "secoes": [
                {
                    "titulo": "Novo conceito: print() e texto",
                    "paragrafos": [
                        "A função print() envia informações para a tela de saída.",
                        "Textos ficam entre aspas e podem ser unidos com +.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Chame print() exibindo um texto informativo.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Comando", "Use print(...) na solução."],
                ["Saída", "A saída exibida deve ter pelo menos 5 caracteres."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Relatório exibido com clareza! Energia atual: {energia}.",
            "dicas": [
                "Escreva print seguido de parênteses.",
                "Coloque um texto entre aspas dentro dos parênteses.",
                'Exemplo de estrutura: print("Malha ativa")',
            ],
        }
    ],
}