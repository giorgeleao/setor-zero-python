# -*- coding: utf-8 -*-
"""Fase 65 — Cidade 02: Malha Conectada | Conceito: divisão inteira // e resto %."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_floordiv = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.FloorDiv) for no in ast.walk(arvore))
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    pacotes = env.get("pacotes_cheios")
    resto = env.get("resto_sinal")
    if (
        tem_floordiv
        and tem_mod
        and isinstance(pacotes, int)
        and not isinstance(pacotes, bool)
        and pacotes >= 1
        and isinstance(resto, (int, float))
        and not isinstance(resto, bool)
        and resto == 0
    ):
        return None
    if not tem_floordiv or not tem_mod:
        return "Use // para calcular pacotes_cheios e % para calcular resto_sinal."
    return "Faça pacotes_cheios ser >= 1 e resto_sinal ser igual a 0."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 65,
    "titulo": "Pacotes e Resto com // e %",
    "conceito_logica": "Divisão inteira (//) e resto da divisão (%)",
    "boas_vindas_aria": "Na Fase 65 você separa quantos pacotes inteiros cabem (//) e qual a sobra exata da divisão (%).",
    "missoes": [
        {
            "titulo": "Calcular pacotes_cheios e resto_sinal",
            "objetivo": "Use // para pacotes_cheios (>= 1) e % para resto_sinal (== 0).",
            "secoes": [
                {
                    "titulo": "Novo conceito: // e %",
                    "paragrafos": [
                        "O operador // faz divisão inteira, descartando casas decimais.",
                        "O operador % devolve o resto da divisão inteira (ótimo para testar múltiplos e pares).",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Calcule pacotes_cheios com // (valor >= 1) e resto_sinal com % (valor == 0).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operadores", "Use // e % no código."],
                ["Variáveis", "pacotes_cheios >= 1 e resto_sinal == 0."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Pacotes e restos calculados! Energia atual: {energia}.",
            "dicas": [
                "Por exemplo, com 20 unidades e grupos de 5: 20 // 5 dá 4 e 20 % 5 dá 0.",
                "Guarde o resultado de // em pacotes_cheios.",
                "Guarde o resultado de % em resto_sinal.",
            ],
        }
    ],
}