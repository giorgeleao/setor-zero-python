# -*- coding: utf-8 -*-
"""Fase 27 - Ranking de Eficiência (1º e 2º)."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para comparar leitura com top1."
    if env.get("top1") != 105 or env.get("top2") != 85:
        return "Com top1 = 85, top2 = 60 e leitura = 105: top1 deve virar 105 e top2 virar 85."
    if saida.strip() != "105 85":
        return "Exibe top1 e top2 com print(top1, top2)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if / elif para atualizar top1 ou top2."
    if env.get("top1") != 100 or env.get("top2") != 88:
        return "Com top1 = 100, top2 = 70 e leitura = 88: top1 continua 100 e top2 vira 88."
    if saida.strip() != "100 88":
        return "Exibe top1 e top2 com print(top1, top2)."
    return None


FASE = {
    "numero": 27,
    "titulo": "Pódio de Eficiência",
    "boas_vindas_aria": "Vamos manter o primeiro e o segundo lugar do ranking sempre atualizados.",
    "missoes": [
        {
            "titulo": "Assumindo o Topo",
            "objetivo": "Com top1 = 85, top2 = 60 e leitura = 105: se leitura > top1, faz top2 = top1 e top1 = leitura; exibe top1, top2.",
            "secoes": [
                {
                    "titulo": "Passando o bastão para o 2º lugar",
                    "paragrafos": [
                        "Antes de substituir top1, salvamos o valor antigo de top1 em top2.",
                    ],
                    "exemplo": "p1 = 40\np2 = 20\nx = 55\nif x > p1:\n    p2 = p1\n    p1 = x\nprint(p1, p2)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "top1": 85, "top2": 60, "leitura": 105},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 45,
            "sucesso": "Pódio atualizado com o novo 1º lugar! Energia atual: {energia}.",
            "dicas": [
                "Dentro de if leitura > top1:, escreve primeiro top2 = top1.",
                "Em seguida, escreve top1 = leitura.",
                "Exibe print(top1, top2) ao final.",
            ],
        },
        {
            "titulo": "Disputa do Segundo Lugar",
            "objetivo": "Com top1 = 100, top2 = 70 e leitura = 88: se leitura > top1 atualiza ambos; elif leitura > top2 atualiza top2 = leitura; exibe top1, top2.",
            "secoes": [
                {
                    "titulo": "Entrando logo atrás do líder",
                    "paragrafos": [
                        "Quando o valor fica entre top2 e top1, apenas top2 é atualizado.",
                    ],
                    "exemplo": "p1 = 80\np2 = 50\nx = 65\nif x > p1:\n    p2 = p1\n    p1 = x\nelif x > p2:\n    p2 = x\nprint(p1, p2)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "top1": 100, "top2": 70, "leitura": 88},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 45,
            "sucesso": "Segundo lugar atualizado! Energia atual: {energia}.",
            "dicas": [
                "Escreve if leitura > top1: e elif leitura > top2:.",
                "No elif, faz top2 = leitura.",
                "Exibe print(top1, top2).",
            ],
        },
    ],
}