# -*- coding: utf-8 -*-
"""Fase 284 — Cidade 06 | Conceito: combinar or e not na Cidade 06."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_or = any(isinstance(no, ast.BoolOp) and isinstance(no.op, ast.Or) for no in ast.walk(arvore))
    tem_not = any(isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.Not) for no in ast.walk(arvore))
    ok = env.get("rota_ativa6")
    if tem_or and tem_not and isinstance(ok, bool) and ok is True:
        return None
    if not (tem_or and tem_not):
        return "Use or e not juntos na mesma expressão para definir rota_ativa6."
    return "A variável rota_ativa6 deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 284,
    "titulo": "Combinação de or e not na Cidade 06",
    "conceito_logica": "Expressão lógica combinando disjunção (or) e negação (not)",
    "boas_vindas_aria": "Na Fase 284 você combina or e not para validar rota_ativa6 na Cidade 06.",
    "missoes": [
        {
            "titulo": "Validar rota_ativa6 = True com or e not",
            "objetivo": "Use or e not no código e deixe rota_ativa6 = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: or + not no Setor 6",
                    "paragrafos": [
                        "Combinar or com not permite aceitar uma rota alternativa ou a ausência de bloqueio.",
                        "Use parênteses para deixar a leitura bem clara.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use or e not para obter rota_ativa6 = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operadores", "Use or e not."],
                ["Resultado", "rota_ativa6 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Combinação or e not validada! Energia atual: {energia}.",
            "dicas": [
                "Defina alternativa = False e bloqueio = False.",
                "Escreva rota_ativa6 = alternativa or (not bloqueio).",
                "False or (not False) resulta em True.",
            ],
        }
    ],
}