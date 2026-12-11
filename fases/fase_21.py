# -*- coding: utf-8 -*-
"""Fase 21: Listas de Dicionários — Capítulo 21 da reconstrução."""
import ast


def _tem_lista_e_dict(arvore):
    tem_lista = any(isinstance(no, ast.List) for no in ast.walk(arvore))
    tem_dict = any(isinstance(no, ast.Dict) for no in ast.walk(arvore))
    return tem_lista and tem_dict


def _tem_for(arvore):
    return any(isinstance(no, ast.For) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_lista_e_dict(arvore):
        return "Crie uma lista [...] contendo dicionários {...} para representar os registros."
    if not saida.strip():
        return "Exiba os cadastros ou um item deles no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_lista_e_dict(arvore) or not _tem_for(arvore):
        return "Combine uma lista de dicionários com um laço 'for' para percorrer cada registro."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos 2 linhas ao percorrer a lista de dicionários."
    return None


FASE = {
    "numero": 21,
    "titulo": "Listas de Dicionários",
    "boas_vindas_aria": (
        "Capítulo 21 — O Registro Geral: Quando cada estação, veículo ou módulo "
        "tem várias informações, juntar dicionários dentro de uma lista cria um "
        "cadastro organizado de verdade!"
    ),
    "regras_ast": [
        ["Lista de dicionários", "Use [...] com vários dicionários {...} dentro."],
        ["Laço for", "Na segunda missão, percorra a lista com for para exibir os itens."],
        ["Campos livres", "Escolha as chaves e valores de cada registro do seu jeito."],
    ],
    "missoes": [
        {
            "titulo": "Cadastro de Módulos",
            "objetivo": "Crie uma lista contendo dicionários de módulos e exiba no terminal com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 110,
            "sucesso": (
                "Cadastro de módulos salvo! A central agora tem uma estrutura "
                "organizada com vários campos por item. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie modulos = [{"nome": "Solar", "ativo": True}, {"nome": "Água", "ativo": True}].',
                "Exiba o resultado com print(modulos) ou print(modulos[0]).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Estruturando o Livro da Cidade",
                    "paragrafos": [
                        "Guardar apenas nomes soltos já não basta: cada módulo do Setor Zero tem nome, capacidade ou status.",
                        "ARIA explica: 'Colocar um dicionário para cada item dentro de uma lista é o formato de muitos dados reais.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'equipes = [{"setor": "Norte", "vagas": 3}, {"setor": "Sul", "vagas": 2}]\nprint(equipes[0])',
                },
            ],
        },
        {
            "titulo": "Listando Cada Ficha com for",
            "objetivo": "Percorra uma lista de dicionários com 'for' e exiba pelo menos 2 linhas no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 115,
            "sucesso": (
                "Leitura em lote concluída! O laço percorreu cada dicionário e "
                "exibiu os dados na tela. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie uma lista de dicionários e use for item in lista: para ler cada um.',
                'Dentro do for, acesse campos como item["nome"] e exiba com print(...).',
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Boletim de Todas as Unidades",
                    "paragrafos": [
                        "A central quer imprimir um resumo para cada unidade cadastrada sem repetir código.",
                        "ARIA orienta: 'A cada volta do for, a variável do laço aponta para um dicionário diferente.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'rotas = [{"codigo": "R1", "status": "ok"}, {"codigo": "R2", "status": "ok"}]\nfor r in rotas:\n    print(f"Rota {r[\'codigo\']}: {r[\'status\']}")',
                },
            ],
        },
    ],
}