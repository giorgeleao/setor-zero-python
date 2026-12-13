# -*- coding: utf-8 -*-
"""Fase 84 — Cidade 02: Malha Conectada | Conceito: comparação exata com ==."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_eq = any(
        isinstance(no, ast.Compare) and any(isinstance(op, ast.Eq) for op in no.ops)
        for no in ast.walk(arvore)
    )
    sincronizado = env.get("sincronizado")
    if tem_eq and isinstance(sincronizado, bool) and sincronizado is True:
        return None
    if not tem_eq:
        return "Use o operador == para testar igualdade exata."
    return "A variável sincronizado precisa terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 84,
    "titulo": "Sincronismo Exato com ==",
    "conceito_logica": "Igualdade estrita (==) para validar correspondência exata",
    "boas_vindas_aria": "Na Fase 84 você usa == para confirmar quando dois valores ou estados coincidem exatamente.",
    "missoes": [
        {
            "titulo": "Confirmar igualdade com ==",
            "objetivo": "Use == em uma condição e deixe sincronizado = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: == vs =",
                    "paragrafos": [
                        "Lembre-se: = guarda um valor na variável; == compara se dois valores são iguais.",
                        "Confundir = com == é um erro clássico — prestar atenção nisso ajuda muito.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use == dentro de um if ou expressão e defina sincronizado = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Comparação", "Use == no código."],
                ["Resultado", "sincronizado deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Sincronismo exato validado com ==! Energia atual: {energia}.",
            "dicas": [
                "Crie canal_atual = 2 e canal_alvo = 2.",
                "Use if canal_atual == canal_alvo: sincronizado = True.",
                "Não esqueça os dois sinais de igual no teste.",
            ],
        }
    ],
}