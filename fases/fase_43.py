# -*- coding: utf-8 -*-
"""Fase 43: Funções Reutilizáveis com Variáveis e Retorno — Capítulo 43 da reconstrução."""
import ast


def _tem_funcao_com_return(arvore):
    for no in ast.walk(arvore):
        if isinstance(no, ast.FunctionDef):
            if any(isinstance(sub, ast.Return) for sub in ast.walk(no)):
                return True
    return False


def _conta_chamadas_funcao(arvore):
    chamadas = 0
    for no in ast.walk(arvore):
        if isinstance(no, ast.Call) and isinstance(no.func, ast.Name):
            if no.func.id not in ("print", "len", "range", "int", "float", "str"):
                chamadas += 1
    return chamadas


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_funcao_com_return(arvore):
        return "Crie uma função com 'def' que devolva um resultado usando 'return'."
    if not saida.strip():
        return "Chame a função e exiba o retorno no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_funcao_com_return(arvore):
        return "Crie uma função com 'def' e 'return' para ser reutilizada no seu código."
    if _conta_chamadas_funcao(arvore) < 2:
        return "Chame a sua função pelo menos 2 vezes para reaproveitar a mesma lógica."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos 2 linhas com os resultados das chamadas da função."
    return None


FASE = {
    "numero": 43,
    "titulo": "Funções Reutilizáveis com Variáveis e Retorno",
    "boas_vindas_aria": (
        "Capítulo 43 — Escreva Uma Vez, Use Várias: O grande valor de uma "
        "função aparece quando ela resolve um problema e pode ser chamada "
        "mais de uma vez sem duplicar lógica!"
    ),
    "regras_ast": [
        ["def + return", "Encapsule a lógica dentro de uma função que retorna um valor."],
        ["Reuso na 2ª missão", "Chame sua função pelo menos duas vezes para gerar múltiplas saídas."],
        ["Estilo próprio", "Escolha os nomes da função, cálculos e mensagens."],
    ],
    "missoes": [
        {
            "titulo": "Função de Cálculo Reutilizável",
            "objetivo": "Crie uma função com 'def' e 'return', chame-a e exiba o resultado com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 210,
            "sucesso": (
                "Função reutilizável criada! O bloco de cálculo ficou limpo e "
                "pronto para ser chamado sempre que precisar. Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva def calcular_margem(): com uma conta e return resultado.",
                "Chame a função e mostre o retorno com print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Padronizando Uma Conta",
                    "paragrafos": [
                        "Em vez de repetir a mesma conta solta em vários pontos, uma função concentra a regra e devolve o valor.",
                        "ARIA explica: 'Funções que retornam dados deixam o restante do código mais limpo.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "def dobro_carga():\n    base = 45\n    return base * 2\n\nprint(dobro_carga())",
                },
            ],
        },
        {
            "titulo": "Chamando a Mesma Função Mais de Uma Vez",
            "objetivo": "Crie uma função com 'def' e 'return' e chame-a pelo menos 2 vezes exibindo no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 215,
            "sucesso": (
                "Reuso validado! Você chamou a função mais de uma vez e obteve "
                "saídas claras no terminal. Energia atual: {energia}."
            ),
            "dicas": [
                "Você pode usar parâmetro (ex.: def avaliar(valor):) ou ajustar variáveis e chamar duas vezes.",
                "Exiba cada chamada com print(...) para gerar pelo menos 2 linhas.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Testando Múltiplos Pontos Com a Mesma Função",
                    "paragrafos": [
                        "A central quer testar mais de um cenário usando a mesma função sem reescrever a lógica inteira.",
                        "ARIA diz: 'Reaproveitar funções é um hábito fundamental de quem escreve bom código.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def rotulo_setor(num):\n    return f"Setor {num} monitorado"\n\nprint(rotulo_setor(1))\nprint(rotulo_setor(2))',
                },
            ],
        },
    ],
}