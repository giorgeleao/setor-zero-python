# -*- coding: utf-8 -*-
"""Fase 29: Diagnóstico de Falhas e Testes de Cenários — Capítulo 29 da reconstrução."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _tem_laco_ou_funcao(arvore):
    return any(isinstance(no, (ast.For, ast.While, ast.FunctionDef)) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Use 'if' para testar uma condição de falha ou alerta no cenário."
    if not saida.strip():
        return "Exiba o diagnóstico do cenário no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore) and not _tem_laco_ou_funcao(arvore):
        return "Use 'if' (junto com 'for', 'while' ou 'def' se quiser) para testar cenários e exibir o resultado."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not linhas:
        return "Exiba pelo menos uma linha de diagnóstico no terminal usando print(...)."
    return None


FASE = {
    "numero": 29,
    "titulo": "Diagnóstico de Falhas e Testes de Cenários",
    "boas_vindas_aria": (
        "Capítulo 29 — Caçando Gargalos Antes do Erro: Programar bem também é "
        "testar cenários, checar condições de falha e verificar se o sistema "
        "responde como esperado!"
    ),
    "regras_ast": [
        ["Teste com if", "Use if para avaliar cenários e tratar situações específicas."],
        ["Diagnóstico visível", "Mostre o resultado da verificação no terminal com print(...)."],
        ["Cenários livres", "Escolha os valores, condições e mensagens do seu diagnóstico."],
    ],
    "missoes": [
        {
            "titulo": "Simulando Cenário de Falha",
            "objetivo": "Crie variáveis de teste e use 'if' para diagnosticar o cenário e exibir com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 145,
            "sucesso": (
                "Cenário testado! Você identificou o comportamento do sistema "
                "antes de colocar em operação. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie uma variável como sinal_ok = False e use if not sinal_ok: (ou if sinal_ok:).',
                'Exiba sua mensagem de diagnóstico com print(...) dentro do bloco.',
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Testando Antes de Ligar",
                    "paragrafos": [
                        "Um relé apresentou comportamento estranho em teste e precisamos simular o cenário para entender a resposta.",
                        "ARIA explica: 'Testar condições com clareza evita surpresas quando o sistema está em produção.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'latencia = 120\nif latencia > 100:\n    print("Latência alta detectada no teste")\nelse:\n    print("Latência dentro do limite")',
                },
            ],
        },
        {
            "titulo": "Bateria de Verificação do Setor",
            "objetivo": "Teste um ou mais cenários com 'if' (e laço ou função, se desejar) e exiba o diagnóstico.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 150,
            "sucesso": (
                "Bateria de testes concluída! A rede passou pela verificação "
                "com diagnóstico claro. Energia atual: {energia}."
            ),
            "dicas": [
                "Combine 'if' com uma lista/laço ou função para testar diferentes valores.",
                "Mostre os resultados no terminal usando print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Conferindo os Pontos Críticos",
                    "paragrafos": [
                        "Antes de fechar o ciclo de testes, a central revisa os pontos mais sensíveis do setor.",
                        "ARIA elogia: 'Pensar em cenários diferentes é o que separa um código que só funciona de um código confiável.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'leituras = [40, 95, 50]\nfor x in leituras:\n    if x > 80:\n        print(f"Alerta no valor {x}")',
                },
            ],
        },
    ],
}