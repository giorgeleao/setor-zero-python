# -*- coding: utf-8 -*-
"""Fase 117 — Cidade 03: Núcleo Violeta | Conceito: acumular seletivamente em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    soma = env.get("soma_selecionada")
    if tem_for and tem_mod and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 6:
        return None
    if not (tem_for and tem_mod):
        return "Combine um laço for com % para acumular seletivamente em soma_selecionada."
    return "Faça soma_selecionada chegar a pelo menos 6."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 117,
    "titulo": "Acumulador Seletivo com %",
    "conceito_logica": "Seleção por resto (%) dentro de repetição for",
    "boas_vindas_aria": "Na Fase 117 você combina for e % para somar apenas os números que atendem à regra de resto.",
    "missoes": [
        {
            "titulo": "Acumular soma_selecionada >= 6",
            "objetivo": "Use for e % para acumular soma_selecionada >= 6.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Soma seletiva",
                    "paragrafos": [
                        "Ao percorrer uma faixa com for, você pode usar % para escolher só certos passos e somá-los.",
                        "Isso permite calcular totais específicos sem somar tudo.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_selecionada = 0, use for e % com if e termine com soma_selecionada >= 6.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e %."],
                ["Meta", "soma_selecionada >= 6."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Soma seletiva concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_selecionada = 0.",
                "Use for i in range(1, 7): e if i % 2 == 0: soma_selecionada += i.",
                "2 + 4 + 6 resulta em 12 (>= 6).",
            ],
        }
    ],
}