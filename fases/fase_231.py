# -*- coding: utf-8 -*-
"""Fase 231 — Cidade 05 | Conceito: guardar comparação com >= diretamente em variável."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_assign_ge = any(
        isinstance(no, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "meta_atingida5" for t in no.targets)
        and isinstance(no.value, ast.Compare)
        and any(isinstance(op, ast.GtE) for op in no.value.ops)
        for no in ast.walk(arvore)
    )
    val = env.get("meta_atingida5")
    if tem_assign_ge and isinstance(val, bool) and val is True:
        return None
    if not tem_assign_ge:
        return "Atribua diretamente uma comparação com >= à variável meta_atingida5."
    return "A comparação com >= deve resultar em True para meta_atingida5."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 231,
    "titulo": "Comparação >= em Variável",
    "conceito_logica": "Armazenar resultado booleano de >= diretamente em variável",
    "boas_vindas_aria": "Na Fase 231 você guarda o resultado de uma comparação com >= direto em meta_atingida5.",
    "missoes": [
        {
            "titulo": "Definir meta_atingida5 = True com >=",
            "objetivo": "Faça meta_atingida5 receber uma comparação com >= que avalie como True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: >= direto na atribuição",
                    "paragrafos": [
                        "Escrever meta_atingida5 = carga >= 50 já grava True ou False na variável sem precisar de if.",
                        "É direto e deixa o código mais enxuto.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina uma variável numérica e faça meta_atingida5 receber uma comparação com >= avaliando True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Atribuição", "meta_atingida5 deve receber comparação com >=."],
                ["Resultado", "meta_atingida5 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Comparação >= armazenada! Energia atual: {energia}.",
            "dicas": [
                "Defina carga = 60.",
                "Escreva meta_atingida5 = carga >= 50.",
                "60 >= 50 resulta em True.",
            ],
        }
    ],
}