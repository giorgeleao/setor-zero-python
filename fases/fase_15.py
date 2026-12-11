# -*- coding: utf-8 -*-
"""Fase 15: Filtros e Contagem Inteligente — Capítulo 15 da reconstrução."""
import ast


def _tem_for(arvore):
    return any(isinstance(no, ast.For) for no in ast.walk(arvore))


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_for(arvore) or not _tem_if(arvore):
        return "Combine um laço 'for' com um 'if' dentro dele para filtrar os valores."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not linhas:
        return "Exiba os itens filtrados usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_for(arvore) or not _tem_if(arvore):
        return "Use 'for' e 'if' juntos para contar apenas os itens que atendem à condição."
    if "contador" not in env or isinstance(env["contador"], bool) or not isinstance(env["contador"], int):
        return "Crie e incremente a variável inteira 'contador' (ex.: contador = 0 e contador += 1)."
    if not saida.strip():
        return "Exiba o valor de 'contador' usando print(contador)."
    return None


FASE = {
    "numero": 15,
    "titulo": "Filtros e Contagem Inteligente",
    "boas_vindas_aria": (
        "Capítulo 15 — Triagem na Rede: Quando temos vários dados, nem todos "
        "exigem ação. Vamos combinar 'for' e 'if' para filtrar o que importa e "
        "contar ocorrências com precisão!"
    ),
    "regras_ast": [
        ["for + if", "Use uma condição if dentro de um laço for para filtrar dados."],
        ["Contador numérico", "Na segunda missão, use uma variável contador para somar ocorrências."],
        ["Lógica livre", "Escolha os valores da sua lista e a regra de filtro que preferir."],
    ],
    "missoes": [
        {
            "titulo": "Filtrando Leituras Críticas",
            "objetivo": "Percorra uma lista com 'for' e use 'if' para exibir apenas os valores que passarem no filtro.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 80,
            "sucesso": (
                "Filtro aplicado com sucesso! Apenas os registros relevantes passaram "
                "pela triagem da rede. Energia atual: {energia}."
            ),
            "dicas": [
                "Crie valores = [20, 55, 80, 15] e percorra com for v in valores:.",
                "Dentro do for, escreva if v > 50: e indente print(v).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Separando o Que Merece Atenção",
                    "paragrafos": [
                        "A central recebeu várias leituras de carga, mas queremos destacar apenas aquelas acima de um limite que você definir.",
                        "ARIA explica: 'Colocar um if dentro de um for permite analisar cada item e agir só quando a condição bater.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "niveis = [10, 45, 70]\nfor n in niveis:\n    if n >= 40:\n        print(n)",
                },
            ],
        },
        {
            "titulo": "Contando Ocorrências com contador",
            "objetivo": "Use 'for', 'if' e a variável 'contador' para contar quantos itens atendem à condição e exiba com print.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 90,
            "sucesso": (
                "Contagem concluída! Você fechou o Bloco 3 dominando listas, "
                "índices, dicionários e filtros com for + if. Energia atual: {energia}."
            ),
            "dicas": [
                "Comece com contador = 0 antes do laço for.",
                "Dentro do if, faça contador += 1 e, ao final fora do laço, use print(contador).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Relatório de Triagem do Setor",
                    "paragrafos": [
                        "Para fechar este bloco, o núcleo quer saber quantos registros atenderam à sua condição de triagem.",
                        "ARIA comemora: 'Com contador += 1 dentro do if, o sistema conta tudo sozinho.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "cargas = [12, 60, 75, 8]\ncontador = 0\nfor c in cargas:\n    if c > 50:\n        contador += 1\nprint(contador)",
                },
            ],
        },
    ],
}