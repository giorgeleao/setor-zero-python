# -*- coding: utf-8 -*-
"""Fase 47: Leitura de Indicadores e Tomada de Decisão — Capítulo 47 da reconstrução."""
import ast


def _tem_for_ou_colecao(arvore):
    return any(isinstance(no, (ast.For, ast.List, ast.Dict)) for no in ast.walk(arvore))


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_for_ou_colecao(arvore) or not _tem_if(arvore):
        return "Combine dados (lista, dicionário ou laço 'for') com 'if' para avaliar indicadores e decidir."
    if not saida.strip():
        return "Exiba a decisão tomada no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Use 'if' para tomar uma decisão baseada nos indicadores do setor."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not linhas:
        return "Exiba a conclusão do indicador no terminal usando print(...)."
    return None


FASE = {
    "numero": 47,
    "titulo": "Leitura de Indicadores e Tomada de Decisão",
    "boas_vindas_aria": (
        "Capítulo 47 — Dados Que Viram Ação: Um indicador sozinho é só um "
        "número; a decisão que você toma a partir dele é o que move o "
        "Setor Zero!"
    ),
    "regras_ast": [
        ["Dados + if", "Avalie indicadores usando condições if/elif/else."],
        ["Ação visível", "Mostre no terminal qual decisão foi tomada."],
        ["Indicadores livres", "Escolha os números, listas, dicionários e critérios que preferir."],
    ],
    "missoes": [
        {
            "titulo": "Decisão Baseada em Leituras",
            "objetivo": "Combine dados (lista, dicionário ou 'for') com 'if' para avaliar um indicador e exibir.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 235,
            "sucesso": (
                "Decisão tomada com base em dados! O indicador orientou a resposta "
                "da central. Energia atual: {energia}."
            ),
            "dicas": [
                "Crie uma lista de medições ou um dicionário e use 'for' + 'if' para avaliar.",
                "Exiba a decisão com print(...) no terminal.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: O Que os Números Dizem",
                    "paragrafos": [
                        "Os sensores enviaram indicadores do setor e a central precisa decidir se mantém o ritmo ou ajusta algo.",
                        "ARIA explica: 'Lógica útil conecta leitura de dados com decisão clara.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'indicadores = [40, 55, 80]\nfor ind in indicadores:\n    if ind >= 75:\n        print(f"Indicador elevado ({ind}): acionar reforço")',
                },
            ],
        },
        {
            "titulo": "Resposta ao Painel de Controle",
            "objetivo": "Use 'if' para avaliar um indicador do setor e exiba a resposta no terminal com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 240,
            "sucesso": (
                "Resposta registrada! O painel recebeu uma orientação clara e "
                "consistente. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie uma variável como reserva = 65 e use if/elif/else para definir a ação.',
                "Mostre a mensagem final com print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Ajustando o Ritmo Operacional",
                    "paragrafos": [
                        "Com os indicadores avaliados, o sistema define o próximo movimento com segurança.",
                        "ARIA diz: 'Cada decisão bem estruturada aproxima a cidade da estabilidade plena.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'eficiencia = 88\nif eficiencia >= 80:\n    print("Eficiência alta: manter operação")\nelse:\n    print("Eficiência moderada: revisar parâmetros")',
                },
            ],
        },
    ],
}