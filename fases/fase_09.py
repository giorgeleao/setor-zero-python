# -*- coding: utf-8 -*-
"""Fase 9: Placas das Avenidas — Maiúsculas com .upper() no Setor Zero."""
import ast


def _tem_metodo(arvore, nome_metodo):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Attribute)
        and no.func.attr == nome_metodo
        for no in ast.walk(arvore)
    )


def _tem_print(arvore):
    return any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == "print"
        for no in ast.walk(arvore)
    )


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_metodo(arvore, "upper"):
        return "Chame .upper() em um texto para convertê-lo em letras maiúsculas."
    placa = env.get("placa_via")
    if not isinstance(placa, str) or not placa.strip() or placa != placa.upper():
        return "Guarde o texto em maiúsculas na variável placa_via."
    return None


def _verificar_m2(arvore, saida, env, ini):
    placa = env.get("placa_via")
    if not isinstance(placa, str) or not placa.strip() or placa != placa.upper():
        return "Defina placa_via usando .upper() antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_print(arvore) or not linhas:
        return "Use print(placa_via) para acender a placa na avenida."
    return None


FASE = {
    "numero": 9,
    "titulo": "Placas das Avenidas",
    "boas_vindas_aria": (
        "Capítulo 1 — O Blecaute: A praça já informa os moradores. Agora precisamos "
        "padronizar as placas das avenidas em caixa alta usando .upper()."
    ),
    "regras_ast": [
        [".upper()", "Transforma as letras de um texto em MAIÚSCULAS."],
        ["print(...)", "Exibe a placa padronizada no console."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Padronizar Nome da Via",
            "objetivo": "Use .upper() em um texto e salve o resultado em placa_via.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "A placa da avenida ficou nítida em caixa alta e acendeu os "
                "postes ao longo da via! Energia atual: {energia}."
            ),
            "dicas": [
                'Escreva algo como texto.upper() e guarde em placa_via.',
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Cruzamento Principal",
                    "paragrafos": [
                        "Os veículos de apoio começam a circular, mas os painéis das avenidas misturam letras minúsculas difíceis de ler à distância.",
                        "ARIA aponta para o controlador: 'O método .upper() deixa o texto inteiro em letras maiúsculas.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Use .upper() sobre um texto ou variável e guarde em placa_via.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'rua = "alameda central"\nletreiro = rua.upper()\nprint(letreiro)',
                },
            ],
        },
        {
            "titulo": "Exibir Placa no Console",
            "objetivo": "Mostre placa_via na tela usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "A sinalização da avenida entrou no ar e guiou a ronda até "
                "o cruzamento Leste! Energia atual: {energia}."
            ),
            "dicas": [
                "Use print(placa_via) para exibir a placa no terminal.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Guia da Ronda",
                    "paragrafos": [
                        "A placa foi convertida; agora o sistema precisa enviar o texto para o painel da via.",
                        "ARIA diz: 'Chame print(placa_via) para confirmar a leitura do letreiro.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha placa_via e chame print(placa_via) para mostrar na saída.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'trecho = "ponte sul"\nsinal = trecho.upper()\nprint(sinal)',
                },
            ],
        },
    ],
}