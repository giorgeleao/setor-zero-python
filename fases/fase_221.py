# -*- coding: utf-8 -*-
"""Fase 221 — Cidade 05 | Conceito: atribuição booleana direta em variável de estado."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_assign_bool = any(
        isinstance(no, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "sensor_setor5" for t in no.targets)
        and isinstance(no.value, ast.Constant)
        and isinstance(no.value.value, bool)
        for no in ast.walk(arvore)
    )
    val = env.get("sensor_setor5")
    if tem_assign_bool and isinstance(val, bool) and val is True:
        return None
    if not tem_assign_bool:
        return "Atribua um valor booleano (True ou False) diretamente a sensor_setor5."
    return "A variável sensor_setor5 deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 221,
    "titulo": "Estado Booleano na Cidade 05",
    "conceito_logica": "Atribuição booleana explícita (True/False) para estado de sensor",
    "boas_vindas_aria": "Na Fase 221 você define sensor_setor5 com um valor booleano explícito na Cidade 05.",
    "missoes": [
        {
            "titulo": "Definir sensor_setor5 = True",
            "objetivo": "Atribua um booleano a sensor_setor5 e deixe o valor True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Variável booleana direta",
                    "paragrafos": [
                        "Valores booleanos em Python são True e False (com a primeira letra maiúscula e sem aspas).",
                        "Eles representam estados binários claros, como ligado/desligado ou ativo/inativo.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Atribua um valor booleano a sensor_setor5 para que termine em True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Variável", "Atribua True ou False a sensor_setor5."],
                ["Resultado", "sensor_setor5 deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Sensor da Cidade 05 ativado! Energia atual: {energia}.",
            "dicas": [
                "Escreva sensor_setor5 = True.",
                "Não coloque aspas em torno de True.",
                "Confira o nome exato: sensor_setor5.",
            ],
        }
    ],
}