# -*- coding: utf-8 -*-
"""Fase 127 — Cidade 03: Núcleo Violeta | Conceito: booleano combinado com and para validar estado."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_bool = any(isinstance(no, ast.Constant) and isinstance(no.value, bool) for no in ast.walk(arvore))
    tem_and = any(isinstance(no, ast.BoolOp) and isinstance(no.op, ast.And) for no in ast.walk(arvore))
    valido = env.get("estado_valido")
    if tem_bool and tem_and and isinstance(valido, bool) and valido is True:
        return None
    if not (tem_bool and tem_and):
        return "Use um valor booleano (True/False) e o operador and para definir estado_valido."
    return "A variável estado_valido deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 127,
    "titulo": "Validação Booleana com and",
    "conceito_logica": "Combinação de booleano e condição com and",
    "boas_vindas_aria": "Na Fase 127 você combina um valor booleano com and para confirmar estado_valido.",
    "missoes": [
        {
            "titulo": "Confirmar estado_valido = True com booleano e and",
            "objetivo": "Use True/False e and para deixar estado_valido = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Booleano + and",
                    "paragrafos": [
                        "Variáveis booleanas podem participar diretamente de expressões com and.",
                        "Só será verdadeiro se todas as partes forem verdadeiras.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use True/False e and e garanta que estado_valido seja True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use booleano (True/False) e and."],
                ["Resultado", "estado_valido deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Estado validado com booleano e and! Energia atual: {energia}.",
            "dicas": [
                "Defina ativo = True e carga = 80.",
                "Escreva estado_valido = ativo and (carga >= 50).",
                "Ambos os lados avaliam como True.",
            ],
        }
    ],
}