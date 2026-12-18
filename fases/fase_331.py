# -*- coding: utf-8 -*-
"""Fase 331 — Montar relatórios em texto com .strip() e .join()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "linhas": ["  N1:OK ", "N2:OK\n", "  N3:OK  "]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Limpe com [l.strip() for l in linhas], una com ', ' e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "linhas": ["  N1:OK ", "N2:OK\n", "  N3:OK  "]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len([l.strip() for l in linhas]) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 331,
    "titulo": "Relatório Limpo",
    "conceito_logica": "Aparar espaços com .strip() e unir linhas em relatório com .join()",
    "boas_vindas_aria": "Fase 331: limpar cada linha antes de chamar .join() evita espaços sobrando no relatório.",
    "missoes": [
        {
            "titulo": "Limpar linhas e unir com ', ' usando .join()",
            "objetivo": "Use print(\", \".join(l.strip() for l in linhas)) para exibir o relatório.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar .strip() em cada linha remove espaços e quebras antes de unir com \", \".join()."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize linhas = [\"  N1:OK \", \"N2:OK\\n\", \"  N3:OK  \"] em uma linha."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = [" a ", "b\\n"]\nprint(" | ".join(x.strip() for x in xs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \", \".join(l.strip() for l in linhas) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Relatório limpo exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(\", \".join(l.strip() for l in linhas))."],
        },
        {
            "titulo": "Contar quantas linhas compõem o lote limpo",
            "objetivo": "Use print(len([l.strip() for l in linhas])) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre a lista limpa confirma o número de registros processados."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantas linhas existem em linhas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = [" a ", "b\\n"]\nprint(len([x.strip() for x in xs]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len([l.strip() for l in linhas]) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem de linhas exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len([l.strip() for l in linhas]))."],
        },
    ],
}
