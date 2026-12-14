# -*- coding: utf-8 -*-
"""Fase 271 — Cidade 06 | Conceito: guardar comparação com != diretamente em variável."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_assign_neq = any(
        isinstance(no, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "divergencia_setor6" for t in no.targets)
        and isinstance(no.value, ast.Compare)
        and any(isinstance(op, ast.NotEq) for op in no.value.ops)
        for no in ast.walk(arvore)
    )
    val = env.get("divergencia_setor6")
    if tem_assign_neq and isinstance(val, bool) and val is True:
        return None
    if not tem_assign_neq:
        return "Atribua diretamente uma comparação com != à variável divergencia_setor6."
    return "A comparação com != deve resultar em True para divergencia_setor6."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 271,
    "titulo": "Comparação != em Variável no Setor 6",
    "conceito_logica": "Armazenar resultado booleano de != diretamente em variável",
    "boas_vindas_aria": "Na Fase 271 você guarda o resultado de uma comparação com != direto em divergencia_setor6.",
    "missoes": [
        {
            "titulo": "Definir divergencia_setor6 = True com !=",
            "objetivo": "Faça divergencia_setor6 receber uma comparação com != que avalie como True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: != direto na atribuição",
                    "paragrafos": [
                        "Escrever divergencia_setor6 = valor_a != valor_b já armazena True ou False diretamente.",
                        "É útil para detectar diferença entre dois sinais sem precisar de um if separado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina dois valores diferentes e faça divergencia_setor6 receber a comparação com !=.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Atribuição", "divergencia_setor6 deve receber comparação com !=."],
                ["Resultado", "divergencia_setor6 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Divergência da Cidade 06 registrada! Energia atual: {energia}.",
            "dicas": [
                "Defina valor_a = 14 e valor_b = 9.",
                "Escreva divergencia_setor6 = valor_a != valor_b.",
                "14 != 9 resulta em True.",
            ],
        }
    ],
}