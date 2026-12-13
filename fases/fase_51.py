# -*- coding: utf-8 -*-
"""Fase 51 — Cidade 02: Malha Conectada | Conceito: variáveis e atribuição."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    for no in ast.walk(arvore):
        if isinstance(no, ast.Assign):
            for alvo in no.targets:
                if isinstance(alvo, ast.Name) and alvo.id == "pulso_malha":
                    val = env.get("pulso_malha")
                    if isinstance(val, int) and not isinstance(val, bool) and val >= 10:
                        return None
                    return "A variável pulso_malha precisa guardar um número inteiro maior ou igual a 10."
    return "Crie e atribua um valor inteiro à variável pulso_malha (ex.: pulso_malha = 15)."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 51,
    "titulo": "Pulso Inicial da Malha",
    "conceito_logica": "Variáveis e atribuição de valores",
    "boas_vindas_aria": "Bem-vindo à Cidade 02 — Malha Conectada! Na Fase 51 você estreia variáveis para registrar o pulso da rede.",
    "missoes": [
        {
            "titulo": "Registrar o pulso da malha",
            "objetivo": "Crie a variável pulso_malha com um valor inteiro de pelo menos 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Variável",
                    "paragrafos": [
                        "Uma variável é um nome que guarda um valor na memória para ser usado depois.",
                        "Em Python, usamos o sinal = para guardar um valor dentro de um nome.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina pulso_malha com um número inteiro maior ou igual a 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Atribuição", "Use nome = valor para criar a variável pulso_malha."],
                ["Tipo", "Use um número inteiro (sem aspas e sem ponto decimal)."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Pulso da malha registrado! Energia atual: {energia}.",
            "dicas": [
                "Escreva o nome pulso_malha à esquerda do sinal =.",
                "Atribua um número inteiro como 10, 12 ou 20.",
                "Exemplo de estrutura: pulso_malha = 12",
            ],
        }
    ],
}