# -*- coding: utf-8 -*-
"""Fase 7: Cofre de Chaves — Contar caracteres com len() no Setor Zero."""
import ast


def _tem_chamada(arvore, nome_func):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == nome_func
        for no in ast.walk(arvore)
    )


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_chamada(arvore, "len"):
        return "Use len(...) para contar quantos caracteres tem um texto."
    tam = env.get("tamanho_senha")
    if not isinstance(tam, int) or isinstance(tam, bool) or tam <= 0:
        return "Guarde a quantidade de caracteres em tamanho_senha (maior que zero)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    tam = env.get("tamanho_senha")
    if not isinstance(tam, int) or isinstance(tam, bool) or tam <= 0:
        return "Calcule tamanho_senha usando len(...) antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_chamada(arvore, "print") or not linhas:
        return "Use print(tamanho_senha) para exibir o tamanho na tela."
    return None


FASE = {
    "numero": 7,
    "titulo": "Cofre de Chaves",
    "boas_vindas_aria": (
        "Capítulo 1 — O Blecaute: A esteira do depósito já funciona. Agora o cofre "
        "de ferramentas exige saber quantos caracteres tem a chave usando len()."
    ),
    "regras_ast": [
        ["len(...)", "Conta quantos caracteres existem em um texto."],
        ["print(...)", "Mostra o total contado na saída."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Medir Tamanho da Chave",
            "objetivo": "Use len(...) sobre um texto e guarde o número em tamanho_senha.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "A fechadura leu o tamanho da chave e destravou o armário de "
                "ferramentas técnicas! Energia atual: {energia}."
            ),
            "dicas": [
                "Chame len(texto) e salve o resultado em tamanho_senha.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: A Porta do Almoxarifado",
                    "paragrafos": [
                        "Dentro do almoxarifado ficam os cabos e peças para ampliar a iluminação do Setor Zero.",
                        "ARIA analisa o teclado: 'A função len() conta quantas letras ou símbolos formam um texto.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Use len(...) em um texto e guarde o valor em tamanho_senha.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'palavra = "farol"\nletras = len(palavra)\nprint(letras)',
                },
            ],
        },
        {
            "titulo": "Exibir Contagem no Painel",
            "objetivo": "Mostre tamanho_senha no console usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "O visor confirmou a contagem e abriu a passagem para o pátio "
                "de manutenção! Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva print(tamanho_senha) para mostrar o número no terminal.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Liberação do Pátio",
                    "paragrafos": [
                        "Com a quantidade verificada, o painel do almoxarifado aguarda a exibição no terminal.",
                        "ARIA diz: 'Imprima tamanho_senha para concluir a checagem da fechadura.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha tamanho_senha e exiba o valor com print(tamanho_senha).",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'senha_teste = "setor"\nqtd = len(senha_teste)\nprint(qtd)',
                },
            ],
        },
    ],
}