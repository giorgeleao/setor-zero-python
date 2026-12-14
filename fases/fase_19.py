# -*- coding: utf-8 -*-
"""Fase 19 — Filtrar elementos de uma lista usando if dentro de for."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [15, 80, 42, 95, 20]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use um for percorrendo leituras e um if dentro dele para exibir valores com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [15, 80, 42, 95, 20]}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos dois valores filtrados com print() dentro do if no laço for."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 19,
    "titulo": "Filtro de Leituras",
    "conceito_logica": "Combinar laço for com condição if para filtrar dados",
    "boas_vindas_aria": "Fase 19: colocar um if dentro de um for permite filtrar só o que importa.",
    "missoes": [
        {
            "titulo": "Filtrar leituras acima de 50",
            "objetivo": "Percorra leituras com for e use if valor > 50: para imprimir com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Você aprende a aninhar blocos: um if dentro de um for testa cada elemento antes de agir.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A lista leituras traz [15, 80, 42, 95, 20]. Queremos destacar apenas leituras acima de 50.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "notas = [4, 9, 6, 8]\nfor n in notas:\n    if n >= 7:\n        print(n)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use for em leituras com um if dentro para mostrar valores maiores que 50 com print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Filtro aplicado com sucesso! Energia atual: {energia}.",
            "dicas": [
                "O if fica indentado dentro do for, e o print() fica indentado dentro do if.",
                "Compare cada item de leituras com > 50.",
            ],
        },
        {
            "titulo": "Formatar itens filtrados com f-string",
            "objetivo": "Use for e if em leituras para exibir ao menos duas mensagens com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Dentro do bloco if do laço, você pode formatar mensagens personalizadas para cada item aprovado.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O centro de controle quer ver uma etiqueta clara para cada leitura que passou no filtro.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'temps = [10, 35, 40]\nfor t in temps:\n    if t >= 30:\n        print(f"Alerta: {t}")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Percorra leituras, filtre com if e exiba mensagens usando print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Mensagens filtradas exibidas! Energia atual: {energia}.",
            "dicas": [
                "Há dois valores acima de 50 em leituras (80 e 95), gerando duas linhas.",
                "Confira os níveis de indentação de for, if e print().",
            ],
        },
    ],
}