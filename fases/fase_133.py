# -*- coding: utf-8 -*-
"""Fase 133 — Cidade 03 | Conceito: multiplicação e divisão combinadas para escala."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_mult = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mult) for no in ast.walk(arvore))
    tem_div = any(isinstance(no, ast.BinOp) and isinstance(no.op, (ast.Div, ast.FloorDiv)) for no in ast.walk(arvore))
    escala = env.get("escala_setor4")
    if tem_mult and tem_div and isinstance(escala, (int, float)) and not isinstance(escala, bool) and escala >= 15:
        return None
    if not (tem_mult and tem_div):
        return "Use multiplicação (*) e divisão (/ ou //) para calcular escala_setor4."
    return "A variável escala_setor4 deve ser >= 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 133,
    "titulo": "Ajuste de Escala (* e /)",
    "conceito_logica": "Combinação de multiplicação e divisão para normalizar valores",
    "boas_vindas_aria": "Na Fase 133 você ajusta a escala de um sinal combinando multiplicação e divisão.",
    "missoes": [
        {
            "titulo": "Calcular escala_setor4 >= 15",
            "objetivo": "Use * e / (ou //) para obter escala_setor4 >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Normalização de escala",
                    "paragrafos": [
                        "Multiplicar e dividir na mesma expressão ajuda a converter unidades ou ajustar faixas de leitura.",
                        "Verifique a ordem das operações com parênteses se precisar.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Calcule escala_setor4 usando * e divisão e deixe o valor >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operações", "Use * e / (ou //)."],
                ["Resultado", "escala_setor4 >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Escala calculada com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Experimente escala_setor4 = (40 * 3) / 4.",
                "40 * 3 = 120 e 120 / 4 = 30 (>= 15).",
                "Confira o nome da variável: escala_setor4.",
            ],
        }
    ],
}