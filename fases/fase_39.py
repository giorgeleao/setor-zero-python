# -*- coding: utf-8 -*-
"""Fase 39: Seleção de Ações por Comando ou Estado — Capítulo 39 da reconstrução."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _tem_funcao_ou_laco(arvore):
    return any(isinstance(no, (ast.FunctionDef, ast.For, ast.While)) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Use 'if' (e 'elif'/'else' se quiser) para selecionar a ação conforme o comando ou estado."
    if not saida.strip():
        return "Exiba a ação executada no terminal usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore) and not _tem_funcao_ou_laco(arvore):
        return "Combine 'if' com função ('def') ou laço ('for'/'while') para executar o fluxo escolhido."
    if not saida.strip():
        return "Exiba o resultado da execução no terminal com print(...)."
    return None


FASE = {
    "numero": 39,
    "titulo": "Seleção de Ações por Comando ou Estado",
    "boas_vindas_aria": (
        "Capítulo 39 — Painel de Comandos: Quase todo sistema reage a um "
        "comando, modo ou estado escolhido. Vamos montar fluxos que respondem "
        "ao comando definido por você!"
    ),
    "regras_ast": [
        ["Seleção com if", "Use if (e elif/else) para direcionar o comportamento do sistema."],
        ["Ação visível", "Mostre no terminal qual ação foi disparada."],
        ["Comandos livres", "Escolha os nomes dos comandos, modos ou estados que preferir."],
    ],
    "missoes": [
        {
            "titulo": "Executando Comando do Painel",
            "objetivo": "Crie uma variável de comando ou modo e use 'if' para executar e exibir a ação correspondente.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 190,
            "sucesso": (
                "Comando executado! O painel respondeu exatamente ao modo "
                "selecionado. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie comando = "diagnostico" e use if comando == "diagnostico": para exibir sua mensagem.',
                "Você pode adicionar elif e else para outros comandos.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: O Console de Operação",
                    "paragrafos": [
                        "O operador envia um comando para o console e o sistema precisa escolher a rotina certa.",
                        "ARIA explica: 'Mapear comandos e estados com if/elif é a base de menus, bots e automações.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'modo = "inspecao"\nif modo == "inspecao":\n    print("Iniciando inspeção dos relés")\nelse:\n    print("Modo padrão ativo")',
                },
            ],
        },
        {
            "titulo": "Fluxo Completo de Resposta",
            "objetivo": "Combine 'if' com função ('def') ou laço para responder a um estado e exibir no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 195,
            "sucesso": (
                "Fluxo de resposta concluído! A cidade executou a ação com "
                "segurança e clareza. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie uma função ou laço junto com if para tratar o estado escolhido e exiba com print(...).',
                "Use sua própria criatividade para nomear comandos e respostas.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Automatizando Respostas da Central",
                    "paragrafos": [
                        "Com respostas organizadas por estado, o Setor Zero ganha agilidade para lidar com diferentes situações.",
                        "ARIA diz: 'Você está pronto para fechar o Bloco 8 com chave de ouro!'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def rodar_acao(acao):\n    if acao == "relatorio":\n        print("Gerando relatório do setor")\n    else:\n        print("Ação alternativa executada")\n\nrodar_acao("relatorio")',
                },
            ],
        },
    ],
}