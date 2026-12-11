# -*- coding: utf-8 -*-
"""Fase 31: Múltiplas Faixas com if, elif e else — Capítulo 31 da reconstrução."""
import ast


def _tem_if_elif(arvore):
    for no in ast.walk(arvore):
        if isinstance(no, ast.If) and len(no.orelse) == 1 and isinstance(no.orelse[0], ast.If):
            return True
    return False


def _eh_numero(val):
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if_elif(arvore):
        return "Use 'if', 'elif' e 'else' para classificar o valor em mais de duas faixas."
    if not saida.strip():
        return "Exiba a classificação no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if_elif(arvore):
        return "Use 'if' e 'elif' para tratar os níveis de prioridade ou carga do setor."
    if not saida.strip():
        return "Exiba o nível escolhido no terminal com print(...)."
    return None


FASE = {
    "numero": 31,
    "titulo": "Múltiplas Faixas com if, elif e else",
    "boas_vindas_aria": (
        "Capítulo 31 — Além do Sim ou Não: Na cidade real, nem tudo se divide "
        "em apenas duas respostas. Vamos usar 'if', 'elif' e 'else' para tratar "
        "várias faixas de operação com clareza!"
    ),
    "regras_ast": [
        ["if / elif / else", "Use pelo menos um bloco elif para avaliar faixas intermediárias."],
        ["Ordem das condições", "Organize as comparações do jeito que fizer sentido para sua faixa."],
        ["Mensagens livres", "Crie os nomes de faixa e avisos que preferir."],
    ],
    "missoes": [
        {
            "titulo": "Classificando Níveis de Carga",
            "objetivo": "Use 'if', 'elif' e 'else' para classificar uma variável numérica em faixas e exiba com print.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 150,
            "sucesso": (
                "Faixas de carga calibradas! A central agora distingue níveis baixos, "
                "médios e altos sem confusão. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie carga = 65 e use if carga >= 80: ..., elif carga >= 40: ..., else: ....',
                "Exiba a classificação com print(...) dentro de cada ramo.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Escalas da Usina",
                    "paragrafos": [
                        "Um painel precisa diferenciar carga baixa, moderada e alta para ajustar a resposta do setor.",
                        "ARIA explica: 'O elif entra quando o if falha, permitindo testar uma nova condição antes do else final.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'temperatura = 28\nif temperatura > 35:\n    print("Faixa quente")\nelif temperatura >= 20:\n    print("Faixa agradável")\nelse:\n    print("Faixa fria")',
                },
            ],
        },
        {
            "titulo": "Prioridade de Atendimento",
            "objetivo": "Use 'if', 'elif' e 'else' para definir a prioridade de um chamado e exiba no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 155,
            "sucesso": (
                "Escala de prioridade definida! Os chamados agora seguem uma "
                "hierarquia clara. Energia atual: {energia}."
            ),
            "dicas": [
                'Defina um valor (ex.: urgencia = 2) e encadeie if, elif e else.',
                "Mostre a ação correspondente com print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Organizando a Urgência",
                    "paragrafos": [
                        "Nem todo chamado tem o mesmo peso. Escalonar prioridades ajuda a equipe a agir no que importa primeiro.",
                        "ARIA diz: 'Com elif, cada caso fica claro e fácil de ler.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'nivel_risco = 1\nif nivel_risco == 1:\n    print("Prioridade máxima")\nelif nivel_risco == 2:\n    print("Prioridade média")\nelse:\n    print("Prioridade baixa")',
                },
            ],
        },
    ],
}