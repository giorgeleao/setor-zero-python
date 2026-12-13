# -*- coding: utf-8 -*-
"""Fase 161 — Cidade 04 | Conceito: atualização composta com *=."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_aug_mult = any(
        isinstance(no, ast.AugAssign)
        and isinstance(no.op, ast.Mult)
        and isinstance(no.target, ast.Name)
        and no.target.id == "ganho_setor5"
        for no in ast.walk(arvore)
    )
    res = env.get("ganho_setor5")
    if tem_aug_mult and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 20:
        return None
    if not tem_aug_mult:
        return "Atualize ganho_setor5 usando *= após criá-la."
    return "Após usar *=, a variável ganho_setor5 deve ser >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 161,
    "titulo": "Multiplicação Composta com *=",
    "conceito_logica": "Atualização de variável por multiplicação direta (*=)",
    "boas_vindas_aria": "Na Fase 161 você usa *= para multiplicar ganho_setor5 diretamente sem repetir o nome da variável.",
    "missoes": [
        {
            "titulo": "Atualizar ganho_setor5 com *= até >= 20",
            "objetivo": "Crie ganho_setor5, use *= e deixe o valor >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Operador *=",
                    "paragrafos": [
                        "Escrever ganho_setor5 *= 3 multiplica o valor atual por 3 e guarda o resultado na própria variável.",
                        "É a forma direta de escrever ganho_setor5 = ganho_setor5 * 3.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina ganho_setor5 inicialmente, aplique *= e termine com ganho_setor5 >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Use ganho_setor5 *= valor."],
                ["Resultado", "ganho_setor5 >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Multiplicação composta aplicada! Energia atual: {energia}.",
            "dicas": [
                "Comece com ganho_setor5 = 8.",
                "Use ganho_setor5 *= 3.",
                "8 * 3 resulta em 24 (>= 20).",
            ],
        }
    ],
}