# -*- coding: utf-8 -*-
"""Fase 229 — Cidade 05 | Conceito: divisão inteira composta com //=."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_aug_floordiv = any(
        isinstance(no, ast.AugAssign)
        and isinstance(no.op, ast.FloorDiv)
        and isinstance(no.target, ast.Name)
        and no.target.id == "partes_setor5"
        for no in ast.walk(arvore)
    )
    val = env.get("partes_setor5")
    if tem_aug_floordiv and isinstance(val, int) and not isinstance(val, bool) and val >= 6:
        return None
    if not tem_aug_floordiv:
        return "Atualize partes_setor5 usando //= após criá-la."
    return "Após usar //=, a variável partes_setor5 deve ser inteira e >= 6."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 229,
    "titulo": "Divisão Inteira Composta com //=",
    "conceito_logica": "Atualização de variável por divisão inteira direta (//=)",
    "boas_vindas_aria": "Na Fase 229 você usa //= para reduzir partes_setor5 por divisão inteira mantendo valor >= 6.",
    "missoes": [
        {
            "titulo": "Atualizar partes_setor5 com //= até >= 6",
            "objetivo": "Crie partes_setor5, use //= e deixe o valor inteiro >= 6.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Operador //=",
                    "paragrafos": [
                        "Escrever partes_setor5 //= 2 divide partes_setor5 por 2 descartando decimais e guarda o resultado na própria variável.",
                        "É a forma direta de escrever partes_setor5 = partes_setor5 // 2.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina partes_setor5 inicialmente, aplique //= e termine com valor inteiro >= 6.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Use partes_setor5 //= valor."],
                ["Resultado", "partes_setor5 inteiro >= 6."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Divisão inteira composta aplicada! Energia atual: {energia}.",
            "dicas": [
                "Comece com partes_setor5 = 17.",
                "Use partes_setor5 //= 2.",
                "17 // 2 resulta em 8 (>= 6).",
            ],
        }
    ],
}