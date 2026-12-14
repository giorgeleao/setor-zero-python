# -*- coding: utf-8 -*-
"""Fase 4: Scanner de Sinais — Descobrir o tipo com type() no Setor Zero."""
import ast


def _tem_chamada(arvore, nome_func):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == nome_func
        for no in ast.walk(arvore)
    )


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_chamada(arvore, "type"):
        return "Chame a função type(...) para descobrir o tipo do dado na memória."
    if "tipo_sinal" not in env or env.get("tipo_sinal") is None:
        return "Guarde o resultado de type(...) dentro da variável tipo_sinal."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if "tipo_sinal" not in env or env.get("tipo_sinal") is None:
        return "Defina tipo_sinal usando type(...) antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_chamada(arvore, "print") or not linhas:
        return "Use print(tipo_sinal) para mostrar o tipo descoberto na tela."
    return None


FASE = {
    "numero": 4,
    "titulo": "Scanner de Sinais",
    "boas_vindas_aria": (
        "Capítulo 1 — O Blecaute: A estação recebeu energia, mas os sensores antigos "
        "misturam números e textos. Vamos usar type() para inspecionar os dados."
    ),
    "regras_ast": [
        ["type(...)", "Identifica se um valor é texto (str), inteiro (int) ou outro tipo."],
        ["print(...)", "Exibe o diagnóstico na saída do terminal."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Inspecionar Pacote de Dados",
            "objetivo": "Use type(...) e guarde o resultado na variável tipo_sinal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "O scanner identificou o formato do sinal e estabilizou o leitor "
                "da torre secundária! Energia atual: {energia}."
            ),
            "dicas": [
                "Crie um dado (como texto entre aspas ou um número) e chame type(dado).",
                "Salve esse retorno em tipo_sinal = type(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Ruído no Receptor",
                    "paragrafos": [
                        "Um cabo antigo envia '220' com aspas, enquanto outro envia 220 sem aspas. Para o olho humano parecem iguais, mas para o Python podem ser diferentes.",
                        "ARIA liga o analisador: 'A função type() mostra exatamente que tipo de dado estamos segurando.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Chame type(...) sobre um valor ou variável e guarde o resultado em tipo_sinal.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'amostra = "90"\nformato = type(amostra)\nprint(formato)',
                },
            ],
        },
        {
            "titulo": "Exibir Diagnóstico do Sinal",
            "objetivo": "Mostre tipo_sinal no console usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "O diagnóstico apareceu no painel e destravou o filtro de leitura "
                "do Setor Zero! Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva print(tipo_sinal) para ver o tipo impresso na tela.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Filtro Ativado",
                    "paragrafos": [
                        "Com o tipo identificado, o painel de diagnóstico precisa exibir o resultado para o operador conferir.",
                        "ARIA comenta: 'Ver o tipo na tela ajuda a evitar erros antes de fazer contas.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha tipo_sinal definido e chame print(tipo_sinal) para exibi-lo.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "medida = 45\nclasse = type(medida)\nprint(classe)",
                },
            ],
        },
    ],
}