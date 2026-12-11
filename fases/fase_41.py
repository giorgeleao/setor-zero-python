# -*- coding: utf-8 -*-
"""Fase 41: Empates, Critérios e Desempate — Capítulo 41 da reconstrução."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _tem_comparacao(arvore):
    return any(isinstance(no, ast.Compare) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore) or not _tem_comparacao(arvore):
        return "Use 'if' com comparação (ex.: ==, > ou >=) para tratar empate ou critério de escolha."
    if not saida.strip():
        return "Exiba o resultado da comparação no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore) or not _tem_comparacao(arvore):
        return "Use 'if' com comparação para definir o critério de desempate e exibir no terminal."
    if not saida.strip():
        return "Exiba a decisão do critério no terminal usando print(...)."
    return None


FASE = {
    "numero": 41,
    "titulo": "Empates, Critérios e Desempate",
    "boas_vindas_aria": (
        "Capítulo 41 — Quando Dois Setores Têm o Mesmo Valor: Na prática, "
        "empates acontecem! Vamos definir critérios claros para decidir quando "
        "dois valores são iguais ou precisam de desempate."
    ),
    "regras_ast": [
        ["if + comparação", "Use ==, !=, > ou >= para comparar valores e tratar empates."],
        ["Critério explícito", "Mostre no terminal qual decisão foi tomada diante do cenário."],
        ["Dados livres", "Escolha os valores, rótulos e mensagens da sua lógica."],
    ],
    "missoes": [
        {
            "titulo": "Detectando Empate Entre Linhas",
            "objetivo": "Crie duas variáveis numéricas e use 'if' com comparação para tratar empate ou maior valor.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 200,
            "sucesso": (
                "Critério de comparação ativo! A central agora sabe identificar "
                "empates sem travar a decisão. Energia atual: {energia}."
            ),
            "dicas": [
                'Defina carga_a = 70 e carga_b = 70 e use if carga_a == carga_b: para detectar empate.',
                "Você também pode usar elif e else para quando uma for maior que a outra.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Igualdade na Subestação",
                    "paragrafos": [
                        "Duas linhas de energia chegaram com exatamente a mesma carga e o controlador precisa saber como reagir.",
                        "ARIA explica: 'Tratar empates de propósito evita que a lógica ignore um caso importante.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'setor_x = 50\nsetor_y = 50\nif setor_x == setor_y:\n    print("Empate de carga entre os setores")\nelif setor_x > setor_y:\n    print("Setor X lidera")\nelse:\n    print("Setor Y lidera")',
                },
            ],
        },
        {
            "titulo": "Regra de Desempate do Turno",
            "objetivo": "Use 'if' com comparação para aplicar um critério de desempate e exiba o resultado.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 205,
            "sucesso": (
                "Regra de desempate configurada! A central tomou uma decisão "
                "clara e previsível. Energia atual: {energia}."
            ),
            "dicas": [
                "Compare valores ou prioridades com ==, > ou >= e exiba sua conclusão com print(...).",
                "Escolha a regra de desempate que fizer mais sentido para o seu cenário.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Escolhendo o Próximo Despacho",
                    "paragrafos": [
                        "Quando dois chamados têm peso parecido, um critério de desempate define quem segue primeiro.",
                        "ARIA diz: 'Regras explícitas deixam o comportamento do sistema transparente.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'prioridade_1 = 3\nprioridade_2 = 3\nreserva_1 = 80\nreserva_2 = 60\nif prioridade_1 == prioridade_2 and reserva_1 >= reserva_2:\n    print("Desempate favorece a unidade 1")\nelse:\n    print("Seguir critério padrão")',
                },
            ],
        },
    ],
}