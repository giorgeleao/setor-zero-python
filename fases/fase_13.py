# -*- coding: utf-8 -*-
"""Fase 13: Percorrendo Listas com for — Capítulo 13 da reconstrução."""
import ast


def _tem_for_em_lista(arvore):
    for no in ast.walk(arvore):
        if isinstance(no, ast.For):
            if isinstance(no.iter, ast.Name):
                return True
            if isinstance(no.iter, ast.List):
                return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_for_em_lista(arvore):
        return "Use 'for item in lista:' para percorrer os elementos de uma lista."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Faça o laço exibir pelo menos 2 linhas ao percorrer a lista."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_for_em_lista(arvore):
        return "Use um laço 'for' para percorrer a lista de cargas e somar os valores."
    if "total" not in env or isinstance(env["total"], bool) or not isinstance(env["total"], (int, float)):
        return "Crie e atualize a variável numérica 'total' ao percorrer a lista."
    if not saida.strip():
        return "Exiba o valor de 'total' usando print(total)."
    return None


FASE = {
    "numero": 13,
    "titulo": "Percorrendo Listas com for",
    "boas_vindas_aria": (
        "Capítulo 13 — Inspeção em Cadeia: Em vez de acessar índice por índice "
        "na mão, o laço 'for' percorre cada item de uma lista automaticamente do "
        "início ao fim!"
    ),
    "regras_ast": [
        ["for item in lista:", "Percorre diretamente cada elemento guardado na lista."],
        ["Sem depender de tamanho fixo", "Funciona mesmo se a lista crescer ou diminuir depois."],
        ["Mensagens e somas livres", "Escreva seus próprios avisos ou valores de carga."],
    ],
    "missoes": [
        {
            "titulo": "Visitando Cada Setor",
            "objetivo": "Crie uma lista e use 'for ... in ...:' para exibir cada item no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 70,
            "sucesso": (
                "Ronda completa! Cada item da lista foi visitado em ordem pelo laço "
                "for. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie bairros = ["Centro", "Vila Nova", "Porto"].',
                'Use for bairro in bairros: e dentro coloque print(f"Checando {bairro}").',
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Ronda pelos Bairros",
                    "paragrafos": [
                        "A equipe de manutenção precisa passar por cada bairro cadastrado e confirmar que o sinal está limpo.",
                        "ARIA diz: 'Com for item in lista:, o Python pega um elemento por vez até acabar a lista.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'zonas = ["Z1", "Z2", "Z3"]\nfor z in zonas:\n    print(f"Zona ativa: {z}")',
                },
            ],
        },
        {
            "titulo": "Somando Cargas da Lista",
            "objetivo": "Crie uma lista de números, some em 'total' usando 'for' e exiba 'total' com print.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 75,
            "sucesso": (
                "Total de cargas calculado! O laço somou cada medição da lista na "
                "variável total. Energia atual: {energia}."
            ),
            "dicas": [
                "Defina cargas = [10, 20, 30] e total = 0 antes do laço.",
                "Dentro de for valor in cargas:, faça total += valor e depois use print(total).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Consolidando Medições",
                    "paragrafos": [
                        "Vários medidores enviaram leituras em uma lista. Precisamos somar todas elas em total para fechar o balanço.",
                        "ARIA explica: 'Acumular dentro de um for sobre a lista é um padrão clássico de programação.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "leituras = [15, 25]\nsoma_leituras = 0\nfor item in leituras:\n    soma_leituras += item\nprint(soma_leituras)",
                },
            ],
        },
    ],
}