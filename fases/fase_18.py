# -*- coding: utf-8 -*-
"""Fase 18: Comporta Automática — Decisão condicional com if no Setor Zero."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _tem_print(arvore):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == "print"
        for no in ast.walk(arvore)
    )


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Escreva um bloco if para testar uma condição antes de agir."
    estado = env.get("estado_comporta")
    if not isinstance(estado, str) or not estado.strip():
        return "Defina um texto em estado_comporta dentro do bloco do if."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Mantenha o bloco if na solução."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_print(arvore) or not linhas:
        return "Use print(...) para mostrar o estado da comporta na tela."
    return None


FASE = {
    "numero": 18,
    "titulo": "Comporta Automática",
    "boas_vindas_aria": (
        "Capítulo 2 — Primeiros Passos: As turbinas eólicas estão ligadas. Agora "
        "os canais de irrigação precisam tomar decisões automáticas usando if."
    ),
    "regras_ast": [
        ["if condição:", "Executa as linhas indentadas apenas quando a condição for verdadeira."],
        ["Indentação", "Use espaços (4 espaços) nas linhas que ficam dentro do if."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Programar Regra com if",
            "objetivo": "Use um if com condição e defina estado_comporta quando a regra rodar.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "A regra condicional funcionou e abriu a comporta de irrigação "
                "do jardim! Energia atual: {energia}."
            ),
            "dicas": [
                "Lembre-se dos dois pontos (:) no final da linha do if e dos espaços na linha de baixo.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Canais do Jardim",
                    "paragrafos": [
                        "Os canteiros do Setor Zero precisam de água apenas quando o nível do reservatório atinge o ponto certo.",
                        "ARIA explica: 'O comando if testa uma condição e só executa o bloco indentado se ela for verdadeira.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Crie uma variável de medição, escreva um if com comparação e salve um texto em estado_comporta.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'chuva = 1\nif chuva == 1:\n    print("Levar guarda-chuva")',
                },
            ],
        },
        {
            "titulo": "Exibir Decisão no Console",
            "objetivo": "Mostre o resultado no terminal usando print(...) dentro ou após o if.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "O painel exibiu o estado da comporta e ligou a irrigação "
                "automática do setor! Energia atual: {energia}."
            ),
            "dicas": [
                "Use print(...) para mostrar o estado na tela quando a condição for atendida.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Irrigação Ativa",
                    "paragrafos": [
                        "A condição já funciona; agora o painel de controle precisa exibir o aviso na saída.",
                        "ARIA diz: 'Use print(...) para confirmar o estado da comporta.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha a estrutura com if e exiba uma mensagem com print(...).",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'chuva = 1\nif chuva == 1:\n    print("Levar guarda-chuva")',
                },
            ],
        },
    ],
}