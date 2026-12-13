# -*- coding: utf-8 -*-
"""Fase 122 — Cidade 03: Núcleo Violeta | Conceito: limites inclusivos com >= e <=."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_ge = any(
        isinstance(no, ast.Compare) and any(isinstance(op, ast.GtE) for op in no.ops)
        for no in ast.walk(arvore)
    )
    tem_le = any(
        isinstance(no, ast.Compare) and any(isinstance(op, ast.LtE) for op in no.ops)
        for no in ast.walk(arvore)
    )
    ok = env.get("limites_ok")
    if tem_ge and tem_le and isinstance(ok, bool) and ok is True:
        return None
    if not (tem_ge and tem_le):
        return "Use >= e <= nas comparações para testar limites inclusivos."
    return "A variável limites_ok deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 122,
    "titulo": "Limites Inclusivos (>= e <=)",
    "conceito_logica": "Uso de >= e <= para incluir os valores de borda",
    "boas_vindas_aria": "Na Fase 122 você usa >= e <= para incluir os próprios valores de borda na validação.",
    "missoes": [
        {
            "titulo": "Validar limites_ok com >= e <=",
            "objetivo": "Use >= e <= no código e deixe limites_ok = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Limites inclusivos",
                    "paragrafos": [
                        "Usar > testa estritamente maior; já >= aceita também o valor exato da borda.",
                        "O mesmo vale para < e <= no limite superior.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use >= e <= em comparações e defina limites_ok = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operadores", "Use >= e <= no código."],
                ["Resultado", "limites_ok deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Limites inclusivos validados! Energia atual: {energia}.",
            "dicas": [
                "Defina valor = 20.",
                "Use limites_ok = (valor >= 20) and (valor <= 50).",
                "Como 20 é igual ao limite inferior, >= retorna True.",
            ],
        }
    ],
}