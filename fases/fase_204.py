# -*- coding: utf-8 -*-
"""Fase 204 — Cidade 05 | Conceito: expressão booleana combinando or e not."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_or = any(isinstance(no, ast.BoolOp) and isinstance(no.op, ast.Or) for no in ast.walk(arvore))
    tem_not = any(isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.Not) for no in ast.walk(arvore))
    ok = env.get("rota_livre7")
    if tem_or and tem_not and isinstance(ok, bool) and ok is True:
        return None
    if not (tem_or and tem_not):
        return "Use or e not juntos na mesma expressão para definir rota_livre7."
    return "A variável rota_livre7 deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 204,
    "titulo": "Rota Livre com or e not",
    "conceito_logica": "Expressão lógica combinando or e not na Cidade 05",
    "boas_vindas_aria": "Na Fase 204 você combina or e not para confirmar rota_livre7.",
    "missoes": [
        {
            "titulo": "Definir rota_livre7 = True com or e not",
            "objetivo": "Use or e not no código e deixe rota_livre7 = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: or e not combinados",
                    "paragrafos": [
                        "Combinar or com not permite aceitar uma via alternativa ou um estado livre de bloqueio.",
                        "Use parênteses quando quiser deixar a leitura clara.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use or e not para obter rota_livre7 = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operadores", "Use or e not."],
                ["Resultado", "rota_livre7 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Rota livre confirmada! Energia atual: {energia}.",
            "dicas": [
                "Crie atalho = False e bloqueado = False.",
                "Escreva rota_livre7 = atalho or (not bloqueado).",
                "not False é True, então rota_livre7 fica True.",
            ],
        }
    ],
}