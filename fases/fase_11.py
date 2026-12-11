# -*- coding: utf-8 -*-
"""Fase 11: Listas de Recursos e Estações — Capítulo 11 da reconstrução."""
import ast


def _tem_lista(arvore):
    return any(isinstance(no, ast.List) for no in ast.walk(arvore))


def _tem_len(arvore):
    return any(
        isinstance(no, ast.Call) and isinstance(no.func, ast.Name) and no.func.id == "len"
        for no in ast.walk(arvore)
    )


def _verificar_m1(arvore, saida, env, ini):
    if "estacoes" not in env or not isinstance(env["estacoes"], list):
        return "Crie a variável 'estacoes' como uma lista (usando colchetes [...])."
    if not _tem_lista(arvore) or len(env["estacoes"]) < 2:
        return "Coloque pelo menos 2 itens dentro da lista 'estacoes'."
    if not saida.strip():
        return "Exiba o conteúdo ou itens da lista 'estacoes' usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if "sensores" not in env or not isinstance(env["sensores"], list):
        return "Crie a lista 'sensores' com colchetes [...]."
    if not _tem_len(arvore):
        return "Use len(sensores) para medir quantos sensores existem na lista."
    if not saida.strip():
        return "Exiba a quantidade de sensores usando print(...)."
    return None


FASE = {
    "numero": 11,
    "titulo": "Listas de Recursos e Estações",
    "boas_vindas_aria": (
        "Capítulo 11 — Inventário da Cidade: Guardar um valor por vez já ajudou muito, "
        "mas agora temos várias estações e sensores ativos. Vamos organizar tudo em "
        "listas Python!"
    ),
    "regras_ast": [
        ["Lista [...]", "Agrupa vários valores em ordem dentro de colchetes."],
        ["len(...)", "Na segunda missão, use len() para descobrir o tamanho da lista."],
        ["Nomes livres", "Escolha os nomes das estações e sensores do seu jeito."],
    ],
    "missoes": [
        {
            "titulo": "Catálogo de Estações",
            "objetivo": "Crie a lista 'estacoes' com pelo menos 2 itens e exiba com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 60,
            "sucesso": (
                "Inventário de estações salvo! O mapa da cidade agora lista cada "
                "ponto operacional em ordem. Energia atual: {energia}."
            ),
            "dicas": [
                'Escreva estacoes = ["Norte", "Sul"] (ou os nomes que você preferir).',
                "Depois exiba com print(estacoes).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Mapeando as Estações",
                    "paragrafos": [
                        "As estações da cidade estão espalhadas por vários trechos e precisam aparecer reunidas em um único cadastro.",
                        "ARIA explica: 'Uma lista mantém vários elementos juntos, na exata ordem em que você os colocou.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'rotas = ["Alfa", "Beta"]\nprint(rotas)',
                },
            ],
        },
        {
            "titulo": "Contagem de Sensores",
            "objetivo": "Crie a lista 'sensores', use len(sensores) e exiba o total com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 65,
            "sucesso": (
                "Sensores contabilizados! A central sabe exatamente quantos pontos "
                "estão monitorando o Setor Zero. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie sensores = ["Térmico", "Hídrico", "Energia"] (ou outros itens).',
                "Use print(len(sensores)) para mostrar quantos elementos há na lista.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Medindo a Cobertura",
                    "paragrafos": [
                        "Antes de expandir a rede, precisamos saber quantos sensores já estão ligados sem contar um por um no olho.",
                        "ARIA orienta: 'A função len() devolve quantos itens existem dentro de uma lista.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'nodes = ["N1", "N2", "N3"]\nprint(len(nodes))',
                },
            ],
        },
    ],
}