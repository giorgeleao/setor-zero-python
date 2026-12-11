# -*- coding: utf-8 -*-
"""Fase 32: Consultando e Filtrando Cadastros — Capítulo 32 da reconstrução."""
import ast


def _tem_for(arvore):
    return any(isinstance(no, ast.For) for no in ast.walk(arvore))


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_for(arvore) or not _tem_if(arvore):
        return "Use 'for' e 'if' juntos para percorrer os registros e selecionar os que atendem ao critério."
    if not saida.strip():
        return "Exiba os registros encontrados usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_for(arvore) or not _tem_if(arvore):
        return "Combine 'for' e 'if' para filtrar registros e mostrar o resultado."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not linhas:
        return "Exiba ao menos uma linha com o resultado da consulta no terminal."
    return None


FASE = {
    "numero": 32,
    "titulo": "Consultando e Filtrando Cadastros",
    "boas_vindas_aria": (
        "Capítulo 32 — Busca em Tabelas da Cidade: Quando temos vários registros "
        "ou leituras, combinar 'for' com 'if' permite localizar rapidamente o "
        "que cumpre a sua regra!"
    ),
    "regras_ast": [
        ["for + if", "Percorra uma coleção com for e filtre os casos desejados com if."],
        ["Saída visível", "Mostre no terminal os itens aprovados pela condição."],
        ["Dados livres", "Monte sua lista de valores ou dicionários e defina seu critério."],
    ],
    "missoes": [
        {
            "titulo": "Selecionando Registros Aprovados",
            "objetivo": "Use 'for' e 'if' para filtrar valores ou registros e exibir os aprovados com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 155,
            "sucesso": (
                "Consulta concluída! Apenas os registros que passaram pelo filtro "
                "foram destacados. Energia atual: {energia}."
            ),
            "dicas": [
                "Crie uma lista de números ou dicionários e use for ... in ...: com if dentro.",
                "Exiba com print(...) apenas quando a condição for verdadeira.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Selecionando Nós Estáveis",
                    "paragrafos": [
                        "A central quer separar apenas os nós ou leituras que atingiram o patamar desejado.",
                        "ARIA explica: 'Filtrar com for e if é a base de qualquer consulta condicional em dados.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'unidades = [{"nome": "U1", "carga": 90}, {"nome": "U2", "carga": 30}]\nfor u in unidades:\n    if u["carga"] >= 50:\n        print(u["nome"])',
                },
            ],
        },
        {
            "titulo": "Relatório de Itens Selecionados",
            "objetivo": "Filtre itens com 'for' e 'if' e exiba um relatório ou lista do resultado no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 160,
            "sucesso": (
                "Relatório filtrado gerado! A central agora tem foco direto no "
                "que importa. Energia atual: {energia}."
            ),
            "dicas": [
                "Você pode usar f-string dentro do if para formatar cada item selecionado.",
                "Certifique-se de que ao menos um item passe no filtro e apareça na saída.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Preparando o Despacho Seletivo",
                    "paragrafos": [
                        "Antes de acionar as equipes, o painel exibe apenas os registros que atendem à regra do turno.",
                        "ARIA diz: 'Com a lógica clara, o código mostra só o que você precisa ver.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'setores_lista = [10, 45, 75, 20]\nfor s in setores_lista:\n    if s > 40:\n        print(f"Leitura selecionada: {s}")',
                },
            ],
        },
    ],
}