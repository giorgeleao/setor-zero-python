# -*- coding: utf-8 -*-
"""Fase 13: Atualizando Mapas — Trocar trechos com .replace() no Setor Zero."""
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
    if not _tem_metodo(arvore, "replace"):
        return 'Use .replace("antigo", "novo") para substituir um trecho de texto.'
    mapa = env.get("mapa_atualizado")
    if not isinstance(mapa, str) or not mapa.strip():
        return "Guarde o texto atualizado na variável mapa_atualizado."
    return None


def _verificar_m2(arvore, saida, env, ini):
    mapa = env.get("mapa_atualizado")
    if not isinstance(mapa, str) or not mapa.strip():
        return "Defina mapa_atualizado usando .replace() antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_print(arvore) or not linhas:
        return "Use print(mapa_atualizado) para mostrar o texto atualizado na tela."
    return None


FASE = {
    "numero": 13,
    "titulo": "Atualizando Mapas",
    "boas_vindas_aria": (
        "Capítulo 2 — Primeiros Passos: O filtro de água está ativo. Agora uma "
        "área antiga foi revitalizada e os mapas precisam atualizar nomes com .replace()."
    ),
    "regras_ast": [
        [".replace(velho, novo)", "Cria um novo texto trocando ocorrências do trecho antigo pelo novo."],
        ["print(...)", "Exibe o mapa atualizado no console."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Substituir Nome no Mapa",
            "objetivo": "Use .replace() em um texto e salve o resultado em mapa_atualizado.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "O nome antigo foi substituído e acendeu os postes do novo "
                "corredor verde! Energia atual: {energia}."
            ),
            "dicas": [
                'Chame .replace("trecho_velho", "trecho_novo") em uma string e salve em mapa_atualizado.',
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Novo Corredor Verde",
                    "paragrafos": [
                        "Um terreno antes abandonado virou área verde e os registros ainda citam o nome antigo.",
                        "ARIA explica: 'O método .replace() troca uma parte do texto por outra sem apagar o original.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Use .replace() sobre um texto e guarde o resultado em mapa_atualizado.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'rota = "setor antigo - pista 1"\nnova_rota = rota.replace("antigo", "novo")\nprint(nova_rota)',
                },
            ],
        },
        {
            "titulo": "Exibir Mapa na Tela",
            "objetivo": "Mostre mapa_atualizado no console usando print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "O mapa atualizado entrou no painel e guiou os pedestres até "
                "a nova alameda! Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva print(mapa_atualizado) para mostrar o texto no terminal.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Placa Atualizada",
                    "paragrafos": [
                        "A nova descrição do mapa está salva; agora falta exibi-la no painel da cidade.",
                        "ARIA diz: 'Chame print(mapa_atualizado) para confirmar a atualização.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha mapa_atualizado e use print(mapa_atualizado) para exibir na tela.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'texto = "bloco velha torre"\nfinal = texto.replace("velha", "nova")\nprint(final)',
                },
            ],
        },
    ],
}