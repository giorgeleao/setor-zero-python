# -*- coding: utf-8 -*-
"""Fase 12: Acesso por Índice e Atualização de Listas — Capítulo 12 da reconstrução."""
import ast


def _tem_subscricao(arvore):
    return any(isinstance(no, ast.Subscript) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if "setores" not in env or not isinstance(env["setores"], list) or len(env["setores"]) < 1:
        return "Crie a lista 'setores' com pelo menos um item antes de acessar por índice."
    if not _tem_subscricao(arvore):
        return "Acesse um item da lista usando colchetes e índice, como setores[0]."
    if not saida.strip():
        return "Exiba o item acessado usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if "alertas" not in env or not isinstance(env["alertas"], list) or len(env["alertas"]) < 1:
        return "Crie a lista 'alertas' com pelo menos um item."
    if not _tem_subscricao(arvore):
        return "Use índice com colchetes (ex.: alertas[0] = ...) para atualizar um item da lista."
    if not saida.strip():
        return "Exiba a lista atualizada ou o item alterado usando print(...)."
    return None


FASE = {
    "numero": 12,
    "titulo": "Acesso por Índice e Atualização de Listas",
    "boas_vindas_aria": (
        "Capítulo 12 — Endereços na Lista: Em Python, cada posição de uma lista "
        "tem um índice começando no 0. Vamos ler posições específicas e atualizar "
        "registros sem recriar a lista inteira!"
    ),
    "regras_ast": [
        ["Índice [0], [1]...", "A primeira posição de uma lista em Python é o índice 0."],
        ["Leitura e alteração", "Você pode ler lista[0] ou alterar lista[0] = novo_valor."],
        ["Saída com print(...)", "Mostre o resultado no terminal para confirmar a operação."],
    ],
    "missoes": [
        {
            "titulo": "Primeiro Item da Fila",
            "objetivo": "Crie a lista 'setores', acesse um elemento por índice (ex.: setores[0]) e exiba com print.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 65,
            "sucesso": (
                "Posição consultada com precisão! A central leu o primeiro registro "
                "da lista sem erros. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie setores = ["Zero", "Norte", "Sul"].',
                "Use print(setores[0]) para exibir o primeiro elemento (índice 0).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: O Primeiro Endereço",
                    "paragrafos": [
                        "O painel de despacho precisa consultar o primeiro setor da fila prioritária para enviar uma equipe de inspeção.",
                        "ARIA lembra: 'Lembre-se de que a contagem de índices em Python começa sempre em 0!'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'linhas = ["L1", "L2"]\nprint(linhas[0])',
                },
            ],
        },
        {
            "titulo": "Atualizando Status na Lista",
            "objetivo": "Crie a lista 'alertas', altere um item usando índice (ex.: alertas[0] = ...) e exiba com print.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 70,
            "sucesso": (
                "Registro atualizado na lista! O status do setor mudou direto na "
                "estrutura de dados. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie alertas = ["Pendente", "Ativo"].',
                'Altere uma posição com alertas[0] = "Resolvido" e exiba com print(alertas).',
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Corrigindo o Painel de Ocorrências",
                    "paragrafos": [
                        "Um alerta antigo na lista já foi resolvido e precisa ter seu status atualizado no lugar certo.",
                        "ARIA explica: 'Atribuir a lista[indice] troca apenas aquela posição sem perder o resto da lista.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'fila = ["Aguardando", "Pronto"]\nfila[0] = "Em curso"\nprint(fila)',
                },
            ],
        },
    ],
}