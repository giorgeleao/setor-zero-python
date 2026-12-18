# -*- coding: utf-8 -*-
"""Fase 273 — Formatar linhas de relatório alinhadas com f-strings."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "nome": "Setor 06", "valor": 95}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina formatar_linha(nome, valor) com f'{nome:<10} | {valor:>3}', chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "itens": [("Norte", 80), ("Sul", 100)],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Percorra itens e exiba cada linha formatada com formatar_linha(nome, valor) usando print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 273,
    "titulo": "Colunas Alinhadas",
    "conceito_logica": "Alinhar colunas em f-strings (: <10 e :>3) dentro de funções de relatório",
    "boas_vindas_aria": "Fase 273: especificadores de largura em f-strings mantêm tabelas alinhadas no terminal.",
    "missoes": [
        {
            "titulo": "Criar formatar_linha(nome, valor) com alinhamento em f-string",
            "objetivo": "Defina formatar_linha(nome, valor) retornando f\"{nome:<10} | {valor:>3}\", chame com nome, valor e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em f-strings, :<10 alinha texto à esquerda em 10 espaços e :>3 alinha números à direita em 3 espaços."]},
                {"titulo": "História e contexto", "paragrafos": ["Formate a linha de nome = \"Setor 06\" com valor = 95."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def linha(rot, num):\n    return f"{rot:<8} | {num:>3}"\n\nprint(linha("A1", 12))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina formatar_linha(nome, valor), chame com nome e valor e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Linha alinhada formatada! Energia atual: {energia}.",
            "dicas": ["Retorne f\"{nome:<10} | {valor:>3}\" e chame print(formatar_linha(nome, valor))."],
        },
        {
            "titulo": "Formatar todas as tuplas de itens com formatar_linha()",
            "objetivo": "Use for nome, valor in itens: print(formatar_linha(nome, valor)).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Reutilizar formatar_linha(nome, valor) em um laço padroniza todas as linhas da tabela."]},
                {"titulo": "História e contexto", "paragrafos": ["Exiba cada par de itens = [(\"Norte\", 80), (\"Sul\", 100)] alinhado."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def linha(rot, num):\n    return f"{rot:<8} | {num:>3}"\n\nfor r, n in [("X", 5), ("Y", 20)]:\n    print(linha(r, n))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Percorra itens e imprima formatar_linha(nome, valor) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Tabela de itens exibida! Energia atual: {energia}.",
            "dicas": ["Use for nome, valor in itens: print(formatar_linha(nome, valor))."],
        },
    ],
}
