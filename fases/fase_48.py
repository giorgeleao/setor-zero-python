# -*- coding: utf-8 -*-
"""Fase 48: Validação de Etapas e Checklist da Rede — Capítulo 48 da reconstrução."""
import ast


def _tem_for_ou_if(arvore):
    return any(isinstance(no, (ast.For, ast.If)) for no in ast.walk(arvore))


def _tem_colecao_ou_variavel(arvore):
    return any(isinstance(no, (ast.List, ast.Dict, ast.Assign)) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_colecao_ou_variavel(arvore) or not _tem_for_ou_if(arvore):
        return "Use variáveis ou coleções com 'for' ou 'if' para validar etapas de um checklist."
    if not saida.strip():
        return "Exiba o andamento da validação no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_for_ou_if(arvore):
        return "Use 'for' ou 'if' para conferir as etapas finais do checklist."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos 2 linhas mostrando a conferência das etapas."
    return None


FASE = {
    "numero": 48,
    "titulo": "Validação de Etapas e Checklist da Rede",
    "boas_vindas_aria": (
        "Capítulo 48 — Conferência Antes do Grande Salto: Antes de encerrar o "
        "primeiro ciclo de 50 fases, vamos montar checklists e validações para "
        "garantir que nenhuma etapa fique para trás!"
    ),
    "regras_ast": [
        ["Checklist com lógica", "Use for ou if para percorrer e conferir etapas."],
        ["Conferência visível", "Mostre no terminal o que foi checado ou validado."],
        ["Etapas livres", "Defina os itens do seu checklist e as mensagens do seu jeito."],
    ],
    "missoes": [
        {
            "titulo": "Conferindo Itens do Checklist",
            "objetivo": "Use variáveis ou coleções com 'for' ou 'if' para validar etapas e exibir com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 240,
            "sucesso": (
                "Checklist conferido! As etapas do setor foram verificadas com "
                "clareza. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie uma lista de etapas (ex.: etapas = ["Energia", "Sensores", "Rotas"]) e percorra com for.',
                "Exiba cada etapa conferida usando print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Passando Pelo Checklist",
                    "paragrafos": [
                        "Um checklist bem executado evita esquecimentos quando vários sistemas precisam estar prontos.",
                        "ARIA explica: 'Automatizar a conferência de etapas deixa o processo mais confiável.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'itens_check = ["Porta lógica", "Bateria", "Link"]\nfor item in itens_check:\n    print(f"[OK] {item}")',
                },
            ],
        },
        {
            "titulo": "Aprovação Final das Etapas",
            "objetivo": "Use 'for' ou 'if' para validar o checklist exibindo pelo menos 2 linhas no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 245,
            "sucesso": (
                "Etapas aprovadas! O Setor Zero está pronto para a Fase 49. "
                "Energia atual: {energia}."
            ),
            "dicas": [
                "Use 'for' ou 'if' para checar condições ou itens e exiba pelo menos 2 linhas com print(...).",
                "Escreva suas próprias mensagens de aprovação.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Selo de Conferência",
                    "paragrafos": [
                        "Com as verificações concluídas, o setor ganha confiança para avançar às duas últimas fases deste bloco.",
                        "ARIA diz: 'Você já chegou à Fase 48 — falta muito pouco para a Fase 50!'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'pronto = True\nif pronto:\n    print("Checklist validado com sucesso")\n    print("Liberado para a próxima fase")',
                },
            ],
        },
    ],
}