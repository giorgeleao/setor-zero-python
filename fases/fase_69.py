# -*- coding: utf-8 -*-
"""Fase 69 — Cidade 02: Malha Conectada | Conceito: definir e chamar função com def."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    nomes_def = [no.name for no in ast.walk(arvore) if isinstance(no, ast.FunctionDef)]
    chamadas = [
        no.func.id
        for no in ast.walk(arvore)
        if isinstance(no, ast.Call) and isinstance(no.func, ast.Name) and no.func.id in nomes_def
    ]
    if nomes_def and chamadas and len(saida.strip()) > 0:
        return None
    if not nomes_def:
        return "Crie uma função usando def nome_da_funcao(): com um bloco indentado."
    if not chamadas:
        return "Após criar a função com def, chame a função pelo nome para ela executar."
    return "Faça a função exibir algo com print(...) quando for chamada."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 69,
    "titulo": "Módulo Reutilizável com def",
    "conceito_logica": "Definição e chamada de função com def",
    "boas_vindas_aria": "Na Fase 69 você cria um bloco reutilizável com def e chama a função para rodar a lógica.",
    "missoes": [
        {
            "titulo": "Criar e chamar uma função",
            "objetivo": "Defina uma função com def, chame-a no código e exiba uma saída.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Funções com def",
                    "paragrafos": [
                        "Uma função agrupa instruções com um nome para organizar melhor o código e evitar repetição.",
                        "Definir a função cria a receita; chamar nome() executa o que está dentro dela.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Escreva def verificar_malha(): com um print dentro e chame verificar_malha() fora do bloco.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Função", "Use def para declarar e chame a função pelo nome."],
                ["Saída", "A chamada deve gerar saída visível."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Função definida e executada com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Comece com def calibrar(): e, indentado, print('Calibrado').",
                "Volte para a margem esquerda e escreva calibrar().",
                "Lembre-se dos dois-pontos : após os parênteses do def.",
            ],
        }
    ],
}