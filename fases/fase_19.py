# -*- coding: utf-8 -*-
"""Fase 19 - Destaque de Desempenho."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para comparar pontos com melhor_pontos e atualizar o líder."
    if env.get("melhor_pontos") != 120 or env.get("lider") != "Setor Norte":
        return "Como pontos (120) supera melhor_pontos (90), lider deve virar 'Setor Norte' e melhor_pontos 120."
    if saida.strip() != "Setor Norte 120":
        return "Exibe lider e melhor_pontos com print(lider, melhor_pontos)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para verificar se meta_atingida (pontos >= meta) foi alcançada."
    if env.get("meta_ok") is not True:
        return "Com pontos = 150 e meta = 120, meta_ok deve ser True."
    if saida.strip() != "True":
        return "Exibe meta_ok com print(meta_ok)."
    return None


FASE = {
    "numero": 19,
    "titulo": "Líder do Setor",
    "boas_vindas_aria": "Vamos identificar quem atingiu a maior pontuação e conferir se a meta do turno foi cumprida.",
    "missoes": [
        {
            "titulo": "Atualizando o Líder",
            "objetivo": 'Com lider = "Setor Sul", melhor_pontos = 90, equipe = "Setor Norte" e pontos = 120: se pontos > melhor_pontos atualiza melhor_pontos e lider; exibe lider, melhor_pontos.',
            "secoes": [
                {
                    "titulo": "Atualizar nome junto com o recorde",
                    "paragrafos": [
                        "Quando o recorde muda, atualizamos tanto o valor quanto o nome associado a ele.",
                    ],
                    "exemplo": 'top = 10\nquem = "A"\np = 20\nif p > top:\n    top = p\n    quem = "B"\nprint(quem, top)',
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "lider": "Setor Sul",
                "melhor_pontos": 90,
                "equipe": "Setor Norte",
                "pontos": 120,
            },
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 55,
            "sucesso": "Líder do turno atualizado! Energia atual: {energia}.",
            "dicas": [
                "Compara if pontos > melhor_pontos:.",
                "Dentro do if, faz melhor_pontos = pontos e lider = equipe.",
                "Exibe print(lider, melhor_pontos).",
            ],
        },
        {
            "titulo": "Meta do Turno",
            "objetivo": "Com pontos = 150 e meta = 120, define meta_ok = pontos >= meta e exibe meta_ok.",
            "secoes": [
                {
                    "titulo": "Validar meta",
                    "paragrafos": [
                        "Comparações com >= verificam se o valor atingiu ou ultrapassou o objetivo.",
                    ],
                    "exemplo": "feito = 50\nalvo = 50\nok = feito >= alvo\nprint(ok)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "pontos": 150, "meta": 120},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 55,
            "sucesso": "Meta do turno validada! Energia atual: {energia}.",
            "dicas": [
                "Escreve meta_ok = pontos >= meta.",
                "Mostra o resultado com print(meta_ok).",
                "Confere o nome da variável meta_ok.",
            ],
        },
    ],
}