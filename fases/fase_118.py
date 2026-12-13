# -*- coding: utf-8 -*-
"""Fase 118 — Cidade 03: Núcleo Violeta | Conceito: função com return booleano."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_ret = any(
        isinstance(no, ast.FunctionDef) and any(isinstance(sub, ast.Return) for sub in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_ret and isinstance(res, bool) and res is True:
        return None
    if not tem_func_ret:
        return "Crie uma função com def e return que devolva um valor booleano."
    return "Chame a função para que resultado seja booleano True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 118,
    "titulo": "Função Predicado (Retorno Booleano)",
    "conceito_logica": "Função com return de valor lógico (True / False)",
    "boas_vindas_aria": "Na Fase 118 você cria uma função que responde com True ou False — ótima para regras de validação.",
    "missoes": [
        {
            "titulo": "Retornar True em função chamada",
            "objetivo": "Defina função com return True e chame a função para que resultado seja True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Função que retorna booleano",
                    "paragrafos": [
                        "Funções que devolvem True ou False funcionam como testes de regra reutilizáveis.",
                        "Ao chamar a função, o valor booleano fica disponível em resultado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Escreva uma função com def que retorne True e chame a função no código.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "Use def e return."],
                ["Resultado", "resultado deve ser booleano True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função booleana validada! Energia atual: {energia}.",
            "dicas": [
                "Crie def validar_nucleo(): return True.",
                "Fora da função, chame validar_nucleo().",
                "Verifique que True não tenha aspas.",
            ],
        }
    ],
}