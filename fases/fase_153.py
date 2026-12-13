# -*- coding: utf-8 -*-
"""Fase 153 — Cidade 04 | Conceito: detectar divergência com != dentro de if."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_neq = any(
        isinstance(no, ast.If)
        and isinstance(no.test, ast.Compare)
        and any(isinstance(op, ast.NotEq) for op in no.test.ops)
        for no in ast.walk(arvore)
    )
    divergente = env.get("divergente")
    if tem_if_neq and isinstance(divergente, bool) and divergente is True:
        return None
    if not tem_if_neq:
        return "Use != dentro de uma condição if para detectar divergência."
    return "A variável divergente deve ser True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 153,
    "titulo": "Detecção de Divergência com !=",
    "conceito_logica": "Condicional if usando != para identificar diferença",
    "boas_vindas_aria": "Na Fase 153 você testa != dentro de um if para sinalizar quando dois valores divergem.",
    "missoes": [
        {
            "titulo": "Marcar divergente = True usando if ... != ...",
            "objetivo": "Use != dentro de if e deixe divergente = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Divergência em if",
                    "paragrafos": [
                        "Colocar != na condição de um if faz o bloco rodar apenas quando os valores comparados são diferentes.",
                        "É útil para checagens de consistência entre leituras.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina dois valores diferentes, teste com if ... != ... e defina divergente = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Condição", "if deve conter !=."],
                ["Resultado", "divergente deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Divergência identificada na Cidade 04! Energia atual: {energia}.",
            "dicas": [
                "Crie leitura_a = 10 e leitura_b = 12.",
                "Use if leitura_a != leitura_b: divergente = True.",
                "10 é diferente de 12, então a condição é verdadeira.",
            ],
        }
    ],
}