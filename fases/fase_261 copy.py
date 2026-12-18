# -*- coding: utf-8 -*-
"""Fase 261 — Cidade 06 | Conceito: atualização decrescente com -= na Cidade 06."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_aug_sub = any(
        isinstance(no, ast.AugAssign)
        and isinstance(no.op, ast.Sub)
        and isinstance(no.target, ast.Name)
        and no.target.id == "reserva_setor6"
        for no in ast.walk(arvore)
    )
    val = env.get("reserva_setor6")
    if tem_aug_sub and isinstance(val, (int, float)) and not isinstance(val, bool) and val >= 15:
        return None
    if not tem_aug_sub:
        return "Atualize reserva_setor6 usando -= após criá-la."
    return "Após usar -=, a variável reserva_setor6 deve ser >= 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 261,
    "titulo": "Desconto Direto com -= na Cidade 06",
    "conceito_logica": "Atualização de variável por subtração composta (-=)",
    "boas_vindas_aria": "Na Fase 261 você usa -= para descontar um valor direto de reserva_setor6 mantendo pelo menos 15.",
    "missoes": [
        {
            "titulo": "Atualizar reserva_setor6 com -= até >= 15",
            "objetivo": "Crie reserva_setor6, use -= e deixe o valor >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Operador -=",
                    "paragrafos": [
                        "Escrever reserva_setor6 -= 5 subtrai 5 do valor atual e guarda o resultado na própria variável.",
                        "É a forma direta de escrever reserva_setor6 = reserva_setor6 - 5.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina reserva_setor6 inicialmente, aplique -= e termine com reserva_setor6 >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Use reserva_setor6 -= valor."],
                ["Resultado", "reserva_setor6 >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Reserva da Cidade 06 ajustada com -=! Energia atual: {energia}.",
            "dicas": [
                "Comece com reserva_setor6 = 25.",
                "Use reserva_setor6 -= 5.",
                "25 - 5 resulta em 20 (>= 15).",
            ],
        }
    ],
}