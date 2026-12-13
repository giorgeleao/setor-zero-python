# -*- coding: utf-8 -*-
"""Fase 132 — Cidade 03 | Conceito: atualização com operador -=."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_aug_sub = any(
        isinstance(no, ast.AugAssign)
        and isinstance(no.op, ast.Sub)
        and isinstance(no.target, ast.Name)
        and no.target.id == "reserva"
        for no in ast.walk(arvore)
    )
    res = env.get("reserva")
    if tem_aug_sub and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 10:
        return None
    if not tem_aug_sub:
        return "Atualize a variável reserva usando -= após criá-la."
    return "Após usar -=, a variável reserva deve continuar >= 10."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 132,
    "titulo": "Redução Controlada com -=",
    "conceito_logica": "Atualização de variável por subtração incremental (-=)",
    "boas_vindas_aria": "Na Fase 132 você usa -= para descontar um consumo direto da variável reserva mantendo saldo >= 10.",
    "missoes": [
        {
            "titulo": "Atualizar reserva com -= mantendo >= 10",
            "objetivo": "Crie reserva, use -= e deixe reserva >= 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Operador -=",
                    "paragrafos": [
                        "Escrever reserva -= 5 reduz o valor de reserva em 5 unidades diretamente.",
                        "É a forma compacta de escrever reserva = reserva - 5.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina reserva inicialmente, aplique -= e termine com reserva >= 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Use reserva -= valor."],
                ["Resultado", "reserva >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Reserva atualizada com -=! Energia atual: {energia}.",
            "dicas": [
                "Comece com reserva = 30.",
                "Use reserva -= 10.",
                "30 - 10 resulta em 20 (>= 10).",
            ],
        }
    ],
}