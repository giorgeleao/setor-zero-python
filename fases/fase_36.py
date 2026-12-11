# -*- coding: utf-8 -*-
"""Fase 36: Estatísticas e Contagem por Categoria — Capítulo 36 da reconstrução."""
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
        return "Use 'for' e 'if' para percorrer os registros e separar os casos por categoria ou regra."
    if not _tem_incremento(arvore):
        return "Atualize um contador (ex.: += 1) para contabilizar os registros encontrados."
    if not saida.strip():
        return "Exiba a contagem ou estatística no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_for(arvore) or not _tem_if(arvore):
        return "Combine 'for' e 'if' para gerar um resumo estatístico dos dados."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not linhas:
        return "Exiba o resultado estatístico no terminal com print(...)."
    return None


FASE = {
    "numero": 36,
    "titulo": "Estatísticas e Contagem por Categoria",
    "boas_vindas_aria": (
        "Capítulo 36 — Radiografia do Setor: Contar quantos itens atendem a uma "
        "condição ajuda a transformar dados soltos em estatísticas úteis para a "
        "cidade!"
    ),
    "regras_ast": [
        ["for + if + contador", "Percorra os itens, teste a condição e incremente o contador."],
        ["Estatística visível", "Mostre o total contado no terminal com print(...)."],
        ["Dados livres", "Escolha a lista, os critérios e os nomes das variáveis."],
    ],
    "missoes": [
        {
            "titulo": "Contando Registros Por Critério",
            "objetivo": "Use 'for', 'if' e incremento (+=) para contar quantos itens atendem à sua regra e exiba.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 175,
            "sucesso": (
                "Estatística registrada! A central agora tem a contagem exata "
                "para apoiar a decisão do setor. Energia atual: {energia}."
            ),
            "dicas": [
                "Crie uma lista de números ou dicionários, defina qtde = 0 antes do for e use qtde += 1 dentro do if.",
                "Exiba o resultado final com print(qtde) ou f-string.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Quantos Estão Acima do Limite?",
                    "paragrafos": [
                        "Um lote de medições chegou à central e precisamos saber quantos pontos superaram o valor de referência.",
                        "ARIA explica: 'Contar ocorrências com for + if é um clássico em relatórios e análises.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'leituras = [15, 60, 85, 30, 90]\naltas = 0\nfor l in leituras:\n    if l >= 60:\n        altas += 1\nprint(f"Leituras altas: {altas}")',
                },
            ],
        },
        {
            "titulo": "Resumo Estatístico do Lote",
            "objetivo": "Use 'for' e 'if' para analisar uma coleção e exiba uma estatística clara no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 180,
            "sucesso": (
                "Resumo estatístico publicado! Os dados ganharam leitura clara "
                "para o painel da cidade. Energia atual: {energia}."
            ),
            "dicas": [
                "Você pode contar dois grupos (ex.: ativos e inativos) ou calcular uma proporção simples.",
                "Exiba a estatística final com print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Painel de Indicadores",
                    "paragrafos": [
                        "A equipe de operação quer enxergar indicadores rápidos antes de abrir a próxima janela de distribuição.",
                        "ARIA diz: 'Transformar dados em números resumidos facilita a leitura humana.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'status_lista = ["ok", "alerta", "ok", "ok"]\nok_count = 0\nfor st in status_lista:\n    if st == "ok":\n        ok_count += 1\nprint(f"Itens ok: {ok_count}")',
                },
            ],
        },
    ],
}