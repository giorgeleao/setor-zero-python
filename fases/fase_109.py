# -*- coding: utf-8 -*-
"""Fase 109 — Cidade 03: Núcleo Violeta | Conceito: função que lê variável externa e retorna cálculo."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_func_ret = any(
        isinstance(no, ast.FunctionDef) and any(isinstance(sub, ast.Return) for sub in ast.walk(no))
        for no in ast.walk(arvore)
    )
    res = env.get("resultado")
    if tem_func_ret and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 20:
        return None
    if not tem_func_ret:
        return "Crie uma função com def e return e chame-a após definir a variável."
    return "Chame a função para que resultado seja >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 109,
    "titulo": "Função Sobre Estado da Rede",
    "conceito_logica": "Função com def e return operando sobre variável definida antes da chamada",
    "boas_vindas_aria": "Na Fase 109 você define uma variável antes e usa uma função com return para calcular o resultado.",
    "missoes": [
        {
            "titulo": "Calcular retorno >= 20 com função",
            "objetivo": "Crie uma variável, defina função com return e chame a função para obter resultado >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Leitura de variáveis na função",
                    "paragrafos": [
                        "Quando uma função é chamada, ela pode ler variáveis que já existem no programa antes da chamada.",
                        "Em seguida, devolve o novo valor usando return.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina uma variável numérica, crie uma função com return (>= 20) e chame a função.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "Use def e return."],
                ["Resultado", "Chame a função para resultado >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função sobre estado da rede executada! Energia atual: {energia}.",
            "dicas": [
                "Defina base = 10 antes da função.",
                "Crie def dobrar(): return base * 2 e chame dobrar().",
                "10 * 2 devolve 20 (>= 20).",
            ],
        }
    ],
}