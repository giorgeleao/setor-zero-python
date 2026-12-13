# -*- coding: utf-8 -*-
"""Fase 77 — Cidade 02: Malha Conectada | Conceito: comparar duas variáveis acumuladas."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    vencedor = env.get("rota_vencedora")
    if tem_if and isinstance(vencedor, str) and len(vencedor.strip()) > 0:
        return None
    if not tem_if:
        return "Use if / else para comparar dois valores e definir rota_vencedora."
    return "Defina rota_vencedora com um texto indicando qual rota ganhou."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 77,
    "titulo": "Disputa Entre Duas Rotas",
    "conceito_logica": "Comparação direta entre duas variáveis de desempenho",
    "boas_vindas_aria": "Na Fase 77 você compara dois caminhos da malha e escolhe qual teve maior pontuação.",
    "missoes": [
        {
            "titulo": "Escolher rota_vencedora",
            "objetivo": "Compare duas variáveis com if e defina rota_vencedora como texto.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Comparar totais",
                    "paragrafos": [
                        "Em lógica, comparar duas variáveis permite escolher entre opções com base em dados reais.",
                        "Use > ou >= para testar qual valor se destaca.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie rota_a e rota_b, compare com if e defina rota_vencedora (texto).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Comparação", "Use if comparando duas variáveis."],
                ["Variável", "rota_vencedora deve ser texto."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Rota vencedora definida! Energia atual: {energia}.",
            "dicas": [
                "Defina rota_a = 80 e rota_b = 60.",
                'Use if rota_a >= rota_b: rota_vencedora = "A" else: rota_vencedora = "B".',
                "Confira a indentação após os dois-pontos.",
            ],
        }
    ],
}