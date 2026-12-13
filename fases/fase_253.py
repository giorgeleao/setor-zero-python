# -*- coding: utf-8 -*-
"""Fase 253 — Cidade 06 | Conceito: multiplicação e divisão combinadas na Cidade 06."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_mult = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mult) for no in ast.walk(arvore))
    tem_div = any(isinstance(no, ast.BinOp) and isinstance(no.op, (ast.Div, ast.FloorDiv)) for no in ast.walk(arvore))
    escala = env.get("escala_setor6")
    if tem_mult and tem_div and isinstance(escala, (int, float)) and not isinstance(escala, bool) and escala >= 15:
        return None
    if not (tem_mult and tem_div):
        return "Use multiplicação (*) e divisão (/ ou //) para calcular escala_setor6."
    return "A variável escala_setor6 deve ser >= 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 253,
    "titulo": "Ajuste de Escala na Cidade 06",
    "conceito_logica": "Combinação de multiplicação e divisão para ajustar escala",
    "boas_vindas_aria": "Na Fase 253 você ajusta escala_setor6 combinando multiplicação e divisão.",
    "missoes": [
        {
            "titulo": "Calcular escala_setor6 >= 15",
            "objetivo": "Use * e / (ou //) para obter escala_setor6 >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Escala no Setor 6",
                    "paragrafos": [
                        "Multiplicar e dividir na mesma expressão ajuda a converter unidades ou ajustar faixas de leitura.",
                        "Verifique se o resultado final fica >= 15.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Calcule escala_setor6 usando * e divisão e deixe o valor >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operações", "Use * e / (ou //)."],
                ["Resultado", "escala_setor6 >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Escala da Cidade 06 ajustada! Energia atual: {energia}.",
            "dicas": [
                "Experimente escala_setor6 = (30 * 4) / 5.",
                "30 * 4 = 120 e 120 / 5 = 24 (>= 15).",
                "Confira o nome da variável: escala_setor6.",
            ],
        }
    ],
}