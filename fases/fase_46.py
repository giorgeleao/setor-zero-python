# -*- coding: utf-8 -*-
"""Fase 46: Funções Auxiliares e Composição de Lógica — Capítulo 46 da reconstrução."""
import ast


def _conta_funcoes(arvore):
    return sum(1 for no in ast.walk(arvore) if isinstance(no, ast.FunctionDef))


def _tem_return(arvore):
    return any(isinstance(no, ast.Return) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if _conta_funcoes(arvore) < 1:
        return "Crie pelo menos uma função com 'def' para encapsular uma etapa da lógica."
    if not saida.strip():
        return "Chame a função e exiba o resultado no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if _conta_funcoes(arvore) < 2 and not _tem_return(arvore):
        return "Crie duas funções auxiliares (ou uma função com 'return' usada por outra) para compor a lógica."
    if _conta_funcoes(arvore) < 1:
        return "Defina suas funções usando 'def'."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos 2 linhas mostrando a composição das etapas."
    return None


FASE = {
    "numero": 46,
    "titulo": "Funções Auxiliares e Composição de Lógica",
    "boas_vindas_aria": (
        "Capítulo 46 — Dividir Para Reconstruir: Quando um problema fica maior, "
        "quebrar a solução em funções pequenas e claras facilita entender, "
        "testar e evoluir cada parte!"
    ),
    "regras_ast": [
        ["Funções com def", "Separe responsabilidades em funções claras e chamadas no código."],
        ["Composição na 2ª missão", "Use mais de uma função ou combine função com return e print."],
        ["Nomes livres", "Escolha os nomes das funções, variáveis e mensagens do seu jeito."],
    ],
    "missoes": [
        {
            "titulo": "Função Auxiliar de Etapa",
            "objetivo": "Crie uma função com 'def' para uma etapa da cidade, chame-a e exiba com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 230,
            "sucesso": (
                "Função auxiliar ativa! A etapa ficou isolada, legível e fácil de "
                "reaproveitar. Energia atual: {energia}."
            ),
            "dicas": [
                'Escreva def preparar_sinal(): com um cálculo ou mensagem e chame preparar_sinal().',
                "Exiba o resultado com print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Separando Responsabilidades",
                    "paragrafos": [
                        "Misturar tudo em um único bloco longo confunde a leitura. Separar uma função para cada tarefa deixa o sistema mais limpo.",
                        "ARIA explica: 'Funções pequenas e focadas são mais fáceis de ler e corrigir.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def formatar_alerta():\n    return "Alerta de carga verificado"\n\nprint(formatar_alerta())',
                },
            ],
        },
        {
            "titulo": "Duas Funções Trabalhando Juntas",
            "objetivo": "Crie funções com 'def' para compor mais de uma etapa e exiba pelo menos 2 linhas no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 235,
            "sucesso": (
                "Composição concluída! Suas funções trabalharam em sequência com "
                "clareza. Energia atual: {energia}."
            ),
            "dicas": [
                "Crie duas funções com 'def' (ex.: uma calcula ou formata e outra exibe ou complementa).",
                "Chame ambas e mostre pelo menos 2 linhas com print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Cadeia de Funções",
                    "paragrafos": [
                        "Uma função pode preparar o dado e outra pode apresentar ou validar o resultado para a central.",
                        "ARIA diz: 'Compor funções é um passo importante rumo a códigos bem estruturados.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def base_energia():\n    return 120\n\ndef mostrar_painel():\n    print(f"Base ativa: {base_energia()}")\n    print("Etapa auxiliar concluída")\n\nmostrar_painel()',
                },
            ],
        },
    ],
}