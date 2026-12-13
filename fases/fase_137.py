# -*- coding: utf-8 -*-
"""Fase 137 — Cidade 03 | Conceito: condição com or dentro de if."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_or = any(
        isinstance(no, ast.If)
        and isinstance(no.test, ast.BoolOp)
        and isinstance(no.test.op, ast.Or)
        for no in ast.walk(arvore)
    )
    ok = env.get("canal_ativo")
    if tem_if_or and isinstance(ok, bool) and ok is True:
        return None
    if not tem_if_or:
        return "Use uma condição com or diretamente no if (ex.: if canal_1 == 1 or canal_2 == 1:)."
    return "A variável canal_ativo deve terminar com True."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 137,
    "titulo": "Ativação por or no if",
    "conceito_logica": "Decisão condicional com or na expressão do if",
    "boas_vindas_aria": "Na Fase 137 você testa duas rotas alternativas dentro de um if usando or.",
    "missoes": [
        {
            "titulo": "Ativar canal_ativo com if ... or ...",
            "objetivo": "Use if com or e deixe canal_ativo = True.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Alternativa no if",
                    "paragrafos": [
                        "Colocar or na condição de um if faz o bloco rodar se qualquer uma das rotas estiver disponível.",
                        "É ideal para redundância e caminhos alternativos.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina variáveis de canal, use if com or e atribua canal_ativo = True.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Condição", "if deve conter or."],
                ["Resultado", "canal_ativo deve ser True."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Canal ativado via or! Energia atual: {energia}.",
            "dicas": [
                "Defina c1 = 0 e c2 = 1.",
                "Use if c1 == 1 or c2 == 1: e dentro faça canal_ativo = True.",
                "Como c2 == 1 é verdadeiro, o bloco executa.",
            ],
        }
    ],
}