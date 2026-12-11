# -*- coding: utf-8 -*-
"""Fase 42: Agrupando e Contando Múltiplas Categorias — Capítulo 42 da reconstrução."""
import ast


def _tem_for(arvore):
    return any(isinstance(no, ast.For) for no in ast.walk(arvore))


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _tem_incremento(arvore):
    for no in ast.walk(arvore):
        if isinstance(no, ast.AugAssign) and isinstance(no.op, ast.Add):
            return True
        if isinstance(no, ast.Assign) and len(no.targets) == 1 and isinstance(no.targets[0], ast.Name):
            if isinstance(no.value, ast.BinOp) and isinstance(no.value.op, ast.Add):
                return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_for(arvore) or not _tem_if(arvore):
        return "Use 'for' e 'if' para percorrer os itens e separar categorias."
    if not _tem_incremento(arvore):
        return "Use contadores (ex.: += 1) para somar a quantidade de cada categoria."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos 2 linhas mostrando as categorias contabilizadas."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_for(arvore) or not _tem_if(arvore):
        return "Combine 'for' e 'if' para agrupar e contabilizar registros no terminal."
    if not saida.strip():
        return "Exiba o resumo das categorias usando print(...)."
    return None


FASE = {
    "numero": 42,
    "titulo": "Agrupando e Contando Múltiplas Categorias",
    "boas_vindas_aria": (
        "Capítulo 42 — Censo de Operações: Quando os dados se dividem em vários "
        "tipos ou grupos, contar cada categoria separadamente dá uma visão "
        "muito mais rica da cidade!"
    ),
    "regras_ast": [
        ["for + if/elif", "Percorra a lista e classifique cada item em uma categoria."],
        ["Contadores por grupo", "Use variáveis separadas para contar cada tipo (ex.: += 1)."],
        ["Categorias livres", "Defina os tipos de ocorrência, módulo ou setor que preferir."],
    ],
    "missoes": [
        {
            "titulo": "Contando Dois ou Mais Grupos",
            "objetivo": "Use 'for', 'if' e contadores para separar e contar categorias em pelo menos 2 linhas de saída.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 205,
            "sucesso": (
                "Censo por categorias concluído! A central agora enxerga a "
                "distribuição exata de cada grupo. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie dois contadores (ex.: tipo_a = 0 e tipo_b = 0) antes do laço for.',
                "Dentro do for, use if e else/elif para incrementar o contador certo e exiba os totais.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Classificando Chamados do Setor",
                    "paragrafos": [
                        "Chegaram vários registros de tipos diferentes e a central precisa saber quantos pertencem a cada grupo.",
                        "ARIA explica: 'Manter um contador por categoria transforma uma lista bruta em resumo gerencial.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'tipos = ["energia", "agua", "energia", "rede"]\nenergia_qtde = 0\noutros_qtde = 0\nfor t in tipos:\n    if t == "energia":\n        energia_qtde += 1\n    else:\n        outros_qtde += 1\nprint(f"Energia: {energia_qtde}")\nprint(f"Outros: {outros_qtde}")',
                },
            ],
        },
        {
            "titulo": "Consolidado de Categorias",
            "objetivo": "Use 'for' e 'if' para contabilizar categorias e exiba o consolidado no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 210,
            "sucesso": (
                "Consolidado publicado! O painel do Setor Zero ganhou mais "
                "clareza operacional. Energia atual: {energia}."
            ),
            "dicas": [
                "Escolha uma lista de valores ou dicionários e agrupe conforme sua regra com if/elif.",
                "Exiba o resultado final com print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Relatório Para a Coordenação",
                    "paragrafos": [
                        "A coordenação do Setor Zero precisa de um panorama rápido antes de liberar novas rotas.",
                        "ARIA diz: 'Organizar dados por categoria é um passo natural rumo a análises maiores.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'niveis = [20, 85, 90, 40]\naltos = 0\nbaixos = 0\nfor n in niveis:\n    if n >= 70:\n        altos += 1\n    else:\n        baixos += 1\nprint(f"Altos: {altos} | Baixos: {baixos}")',
                },
            ],
        },
    ],
}