# -*- coding: utf-8 -*-
"""Fase 125 — Cidade 03: Núcleo Violeta | Conceito: contar itens acima de um limiar em for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    qtd = env.get("acima_limiar")
    if tem_for and tem_if and isinstance(qtd, int) and not isinstance(qtd, bool) and qtd >= 3:
        return None
    if not (tem_for and tem_if):
        return "Combine for e if para contar quantos itens superam o limiar."
    return "A variável acima_limiar deve ser inteira e >= 3."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 125,
    "titulo": "Contagem Acima do Limiar",
    "conceito_logica": "Contagem condicional de elementos acima de um valor de corte",
    "boas_vindas_aria": "Na Fase 125 você percorre uma faixa com for e conta quantos passos superam o limiar.",
    "missoes": [
        {
            "titulo": "Contar acima_limiar >= 3",
            "objetivo": "Use for e if para contar pelo menos 3 itens em acima_limiar.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Contagem por limiar",
                    "paragrafos": [
                        "Contar quantos valores passam de um corte ajuda a avaliar desempenho e frequência.",
                        "Use um contador iniciado em 0 e some +1 quando o if for verdadeiro.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie acima_limiar = 0, use for e if e conte pelo menos 3 ocorrências.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e if."],
                ["Contador", "acima_limiar inteiro >= 3."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Contagem acima do limiar concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com acima_limiar = 0.",
                "Use for n in range(1, 8): e if n >= 5: acima_limiar += 1.",
                "Os valores 5, 6 e 7 atendem (total 3).",
            ],
        }
    ],
}