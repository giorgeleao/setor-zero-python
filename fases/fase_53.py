# -*- coding: utf-8 -*-
"""Fase 53 — Cidade 02: Malha Conectada | Conceito: atualização incremental com +=."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    usou_aug_add = any(
        isinstance(no, ast.AugAssign) and isinstance(no.op, ast.Add) and isinstance(no.target, ast.Name) and no.target.id == "fluxo"
        for no in ast.walk(arvore)
    )
    fluxo = env.get("fluxo")
    if usou_aug_add and isinstance(fluxo, (int, float)) and not isinstance(fluxo, bool) and fluxo >= 20:
        return None
    if not usou_aug_add:
        return "Atualize a variável fluxo usando += após criá-la."
    return "Após somar com +=, o valor de fluxo precisa ser de pelo menos 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 53,
    "titulo": "Reforço de Fluxo (+=)",
    "conceito_logica": "Atualização de variável com operador += ",
    "boas_vindas_aria": "Na Fase 53 você aprende += para somar um valor direto ao que já está guardado na variável.",
    "missoes": [
        {
            "titulo": "Incrementar fluxo com +=",
            "objetivo": "Crie fluxo, atualize com += e deixe fluxo com valor >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Operador +=",
                    "paragrafos": [
                        "Escrever fluxo += 8 significa pegar o valor atual de fluxo e somar 8 a ele.",
                        "A variável precisa existir antes de usar +=.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina fluxo inicialmente, use fluxo += ... e termine com fluxo >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Pré-requisito", "A variável fluxo deve ser criada antes de usar +=."],
                ["Operador", "Use fluxo += valor para somar sobre o valor anterior."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Fluxo reforçado com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Primeiro dê um valor inicial para fluxo, como fluxo = 10.",
                "Na linha seguinte, use fluxo += 10 (ou outro valor que atinja >= 20).",
                "Exemplo de estrutura: fluxo = 12 / fluxo += 10",
            ],
        }
    ],
}