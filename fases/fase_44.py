# -*- coding: utf-8 -*-
"""Fase 44: Simulação de Cenários e Atualização de Estado — Capítulo 44 da reconstrução."""
import ast


def _tem_laco_ou_if(arvore):
    return any(isinstance(no, (ast.For, ast.While, ast.If)) for no in ast.walk(arvore))


def _tem_atribuicao_ou_incremento(arvore):
    return any(isinstance(no, (ast.Assign, ast.AugAssign)) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_laco_ou_if(arvore) or not _tem_atribuicao_ou_incremento(arvore):
        return "Crie uma variável de estado e atualize-a com 'if', 'for' ou 'while' durante a simulação."
    if not saida.strip():
        return "Exiba o estado simulado no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_laco_ou_if(arvore):
        return "Use 'for', 'while' ou 'if' para simular uma evolução de cenário e exibir no terminal."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos 2 linhas mostrando a simulação do cenário."
    return None


FASE = {
    "numero": 44,
    "titulo": "Simulação de Cenários e Atualização de Estado",
    "boas_vindas_aria": (
        "Capítulo 44 — Simulando Antes de Agir: Simular mudanças de estado em "
        "um ambiente controlado ajuda a enxergar como o sistema evolui passo a "
        "passo!"
    ),
    "regras_ast": [
        ["Estado mutável", "Atualize variáveis ao longo de um laço ou condição."],
        ["Simulação visível", "Mostre o progresso ou resultado do cenário com print(...)."],
        ["Cenários livres", "Crie sua própria simulação de carga, fila, nível ou clima."],
    ],
    "missoes": [
        {
            "titulo": "Simulando Evolução de um Recurso",
            "objetivo": "Crie uma variável de estado, atualize-a com 'for', 'while' ou 'if' e exiba com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 215,
            "sucesso": (
                "Simulação concluída! Você acompanhou a mudança de estado com "
                "clareza. Energia atual: {energia}."
            ),
            "dicas": [
                'Comece com bateria = 20 e use um laço for ou while para somar ou ajustar o valor.',
                "Exiba o estado final ou passo a passo com print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Recarga em Etapas",
                    "paragrafos": [
                        "Antes de liberar uma nova carga, a central simula como o nível de energia se comporta ao longo de rodadas.",
                        "ARIA explica: 'Simular cenários em código permite testar ideias sem risco na rede.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'carga_sim = 10\nfor passo in range(3):\n    carga_sim += 15\nprint(f"Carga simulada: {carga_sim}")',
                },
            ],
        },
        {
            "titulo": "Acompanhando Etapas da Simulação",
            "objetivo": "Simule um cenário com 'for', 'while' ou 'if' exibindo pelo menos 2 linhas no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 220,
            "sucesso": (
                "Etapas simuladas com sucesso! A central agora tem base para "
                "avançar na simulação. Energia atual: {energia}."
            ),
            "dicas": [
                "Use print(...) dentro de um laço ou em mais de um ponto para mostrar a evolução do cenário.",
                "Escolha o tema da simulação que você achar mais interessante.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Testando a Resposta da Rede",
                    "paragrafos": [
                        "Ver cada etapa da simulação ajuda a conferir se a lógica avança como esperado.",
                        "ARIA diz: 'Você já está a um passo da Fase 45!'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'etapa = 1\nwhile etapa <= 2:\n    print(f"Simulando etapa {etapa}")\n    etapa += 1',
                },
            ],
        },
    ],
}