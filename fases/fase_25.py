# -*- coding: utf-8 -*-
"""Fase 25: Despacho e Fila da Cidade — Capítulo 25 da reconstrução."""
import ast


def _tem_estrutura_combinada(arvore):
    tem_colecao = any(isinstance(no, (ast.List, ast.Dict)) for no in ast.walk(arvore))
    tem_fluxo = any(isinstance(no, (ast.For, ast.While, ast.If, ast.FunctionDef)) for no in ast.walk(arvore))
    return tem_colecao and tem_fluxo


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_estrutura_combinada(arvore):
        return "Combine uma estrutura de dados (lista ou dicionário) com controle de fluxo (for, while, if ou def)."
    if not saida.strip():
        return "Exiba o despacho ou o estado da fila no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_estrutura_combinada(arvore):
        return "Use uma lista ou dicionário junto com for, while, if ou def para fechar o despacho do Bloco 5."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos 2 linhas de relatório para concluir o capítulo."
    return None


FASE = {
    "numero": 25,
    "titulo": "Despacho e Fila da Cidade",
    "boas_vindas_aria": (
        "Capítulo 25 — Metade do Primeiro Setor: Chegamos à Fase 25! Agora "
        "vamos coordenar filas e despachos combinando dados estruturados com "
        "lógica para manter a cidade em movimento."
    ),
    "regras_ast": [
        ["Dados + controle", "Combine lista ou dicionário com for, while, if ou def."],
        ["Saída clara", "Mostre o andamento ou resumo do despacho com print(...)."],
        ["Estilo próprio", "Monte a fila, as regras e os textos do seu jeito."],
    ],
    "missoes": [
        {
            "titulo": "Despacho da Fila de Chamados",
            "objetivo": "Combine uma lista ou dicionário com for, while, if ou def para atender chamados e exibir.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 130,
            "sucesso": (
                "Chamados despachados! A central processou a fila com clareza e "
                "autonomia. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie chamados = ["Luz", "Água", "Rede"] e percorra com for c in chamados: exibindo cada atendimento.',
                "Você também pode usar if dentro do laço para destacar algum chamado específico.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: A Fila de Atendimento",
                    "paragrafos": [
                        "Vários chamados chegaram ao painel central e precisam ser atendidos de forma organizada.",
                        "ARIA explica: 'Estruturar os dados e aplicar uma regra de fluxo transforma uma lista em ação.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'pedidos = ["P1", "P2"]\nfor p in pedidos:\n    print(f"Atendendo {p}")',
                },
            ],
        },
        {
            "titulo": "Balanço da Metade do Setor 01",
            "objetivo": "Crie uma solução combinando dados e lógica que exiba pelo menos 2 linhas no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 150,
            "sucesso": (
                "Bloco 5 concluído! Você alcançou a Fase 25 com cadastros, "
                "buscas, tratamento de texto, ciclos e despachos. Energia atual: {energia}."
            ),
            "dicas": [
                "Combine uma lista ou dicionário com for/if/def e gere pelo menos 2 linhas com print(...).",
                "Conte o avanço da cidade do seu jeito para encerrar o bloco.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Marco da Fase 25",
                    "paragrafos": [
                        "A metade do primeiro bloco de 50 fases foi alcançada. Os sistemas do Setor Zero estão cada vez mais integrados.",
                        "ARIA comemora: 'Você está construindo base sólida para criar programas reais em Python.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def fechar_turno():\n    resumo = {"setor": "Zero", "marco": 25}\n    print(f"Setor {resumo[\'setor\']} — marco {resumo[\'marco\']}")\n    print("Turno encerrado com sucesso")\n\nfechar_turno()',
                },
            ],
        },
    ],
}