# -*- coding: utf-8 -*-
"""Fase 82 — Cidade 02: Malha Conectada | Conceito: passo customizado em range(inicio, fim, passo)."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_range_3 = any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == "range"
        and len(no.args) == 3
        for no in ast.walk(arvore)
    )
    total = env.get("total_saltos")
    if tem_for and tem_range_3 and isinstance(total, (int, float)) and not isinstance(total, bool) and total >= 12:
        return None
    if not (tem_for and tem_range_3):
        return "Use range(inicio, fim, passo) com 3 argumentos dentro de um laço for."
    return "Faça total_saltos chegar a pelo menos 12 ao final."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 82,
    "titulo": "Saltos na Rede com range(a, b, passo)",
    "conceito_logica": "Repetição com intervalo de salto em range(inicio, fim, passo)",
    "boas_vindas_aria": "Na Fase 82 você usa o terceiro parâmetro de range() para pular de 2 em 2 ou em outro passo.",
    "missoes": [
        {
            "titulo": "Percorrer com salto em range()",
            "objetivo": "Use for com range(inicio, fim, passo) e deixe total_saltos >= 12.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Terceiro argumento de range()",
                    "paragrafos": [
                        "O terceiro número em range(0, 10, 2) indica de quanto em quanto o valor avança (0, 2, 4, 6, 8).",
                        "Permite inspecionar nós alternados ou em intervalos regulares.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie total_saltos = 0, use range com 3 números e acumule pelo menos 12.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Sintaxe", "Use range(a, b, c) com exatamente 3 argumentos."],
                ["Meta", "total_saltos deve ser >= 12."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Leitura em saltos concluída! Energia atual: {energia}.",
            "dicas": [
                "Inicie total_saltos = 0.",
                "Use for x in range(2, 10, 2): e faça total_saltos += x.",
                "2 + 4 + 6 + 8 resulta em 20.",
            ],
        }
    ],
}