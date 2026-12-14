# -*- coding: utf-8 -*-
"""Fase 12: Filtro de Relatórios — Buscar trecho com in no Setor Zero."""
import ast


def _tem_operador_in(arvore):
    return any(
        isinstance(no, ast.Compare) and any(isinstance(op, ast.In) for op in no.ops)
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
    if not _tem_operador_in(arvore):
        return "Use o operador in para verificar se um trecho aparece dentro de um texto."
    if "tem_alerta" not in env or not isinstance(env.get("tem_alerta"), bool):
        return "Guarde o resultado verdadeiro/falso (True ou False) na variável tem_alerta."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if "tem_alerta" not in env or not isinstance(env.get("tem_alerta"), bool):
        return "Defina tem_alerta usando o operador in antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_print(arvore) or not linhas:
        return "Use print(tem_alerta) para mostrar o resultado da verificação."
    return None


FASE = {
    "numero": 12,
    "titulo": "Filtro de Relatórios",
    "boas_vindas_aria": (
        "Capítulo 2 — Primeiros Passos: Com o cadastro ativo, os sensores de água "
        "mandam boletins. Vamos usar o operador in para detectar palavras-chave."
    ),
    "regras_ast": [
        ["in", "Verifica se um texto está contido dentro de outro e retorna True ou False."],
        ["print(...)", "Exibe o resultado na saída do terminal."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Detectar Trecho no Boletim",
            "objetivo": "Use in em uma comparação e guarde o resultado em tem_alerta.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "O filtro varreu o boletim e ativou o painel de monitoramento "
                "do reservatório! Energia atual: {energia}."
            ),
            "dicas": [
                'Use a forma "trecho" in texto_maior e guarde em tem_alerta.',
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Estação de Água",
                    "paragrafos": [
                        "Os sensores do reservatório enviam frases longas sobre pressão e vazão a cada minuto.",
                        "ARIA explica: 'O operador in diz se um pedaço de texto existe dentro de outro, devolvendo True ou False.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Crie um texto, teste a presença de um trecho com in e salve o resultado em tem_alerta.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'boletim = "bomba ligada no setor sul"\nencontrou = "ligada" in boletim\nprint(encontrou)',
                },
            ],
        },
        {
            "titulo": "Exibir Resultado do Filtro",
            "objetivo": "Mostre tem_alerta na tela usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "O estado do filtro apareceu no console e ligou a luz indicadora "
                "da bomba hidráulica! Energia atual: {energia}."
            ),
            "dicas": [
                "Chame print(tem_alerta) para ver True ou False na saída.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Indicador da Bomba",
                    "paragrafos": [
                        "O resultado booleano já está guardado; agora o painel precisa mostrá-lo ao operador.",
                        "ARIA diz: 'Chame print(tem_alerta) para concluir a leitura do boletim.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha tem_alerta e use print(tem_alerta) para exibir na tela.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'aviso = "nivel estavel hoje"\nchecado = "nivel" in aviso\nprint(checado)',
                },
            ],
        },
    ],
}