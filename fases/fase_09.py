# -*- coding: utf-8 -*-
"""Fase 9: Blocos Reutilizáveis com def — Capítulo 9 da reconstrução."""
import ast


def _tem_funcao_def(arvore):
    return any(isinstance(no, ast.FunctionDef) for no in ast.walk(arvore))


def _tem_chamada_funcao(arvore, nomes_excluidos=("print", "range")):
    for no in ast.walk(arvore):
        if isinstance(no, ast.Call) and isinstance(no.func, ast.Name):
            if no.func.id not in nomes_excluidos:
                return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_funcao_def(arvore):
        return "Crie uma função usando 'def nome_da_funcao():' com bloco indentado."
    if not _tem_chamada_funcao(arvore):
        return "Chame a função que você criou (ex.: saudar_setor()) para executá-la."
    if not saida.strip():
        return "Coloque um comando print(...) dentro da sua função para ela exibir algo ao ser chamada."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_funcao_def(arvore):
        return "Defina uma função com 'def' para encapsular o diagnóstico do sistema."
    if not _tem_chamada_funcao(arvore):
        return "Chame sua função no código para que ela seja executada."
    if not saida.strip():
        return "Exiba uma mensagem dentro da função quando ela for chamada."
    return None


FASE = {
    "numero": 9,
    "titulo": "Blocos Reutilizáveis com def",
    "boas_vindas_aria": (
        "Capítulo 9 — Ferramentas Sob Demanda: À medida que o Setor Zero cresce, "
        "organizar rotinas em funções com 'def' deixa o código limpo, legível e "
        "pronto para ser chamado sempre que precisarmos."
    ),
    "regras_ast": [
        ["def nome():", "Crie uma função sem parâmetros com bloco indentado."],
        ["Chamada da função", "Escreva nome() fora do bloco def para rodar a função."],
        ["Saída interna", "Use print(...) dentro da função para mostrar a resposta."],
    ],
    "missoes": [
        {
            "titulo": "Rotina de Boas-Vindas do Setor",
            "objetivo": "Crie uma função com 'def' que exiba uma mensagem e chame essa função no código.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 55,
            "sucesso": (
                "Rotina registrada e executada! A central agora dispara seu aviso "
                "padrão sempre que a função é chamada. Energia atual: {energia}."
            ),
            "dicas": [
                'Escreva def anunciar(): e na linha seguinte (indentada) coloque print("Sua mensagem").',
                "Depois, fora da indentação, escreva anunciar() para chamar a função.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Criando um Comando Próprio",
                    "paragrafos": [
                        "Definir uma função não executa o código na hora: ela guarda uma receita pronta para quando você chamar o nome dela.",
                        "ARIA explica: 'Crie a função com def e depois chame pelo nome para ver a mágica acontecer.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def avisar_base():\n    print("Base operacional pronta")\n\navisar_base()',
                },
            ],
        },
        {
            "titulo": "Checagem Rápida de Rede",
            "objetivo": "Crie outra função com 'def' para o diagnóstico da rede e chame-a para exibir a saída.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 60,
            "sucesso": (
                "Diagnóstico modular concluído! Seu código ficou mais organizado e "
                "pronto para escalar. Energia atual: {energia}."
            ),
            "dicas": [
                "Use um nome claro como def checar_rede(): com um print(...) indentado.",
                "Não esqueça de chamar checar_rede() na última linha fora do bloco def.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Organizando os Módulos da Cidade",
                    "paragrafos": [
                        "Dividir tarefas em funções pequenas evita bagunça quando o projeto cresce.",
                        "ARIA elogia: 'É assim que engenheiros e desenvolvedores mantêm sistemas fáceis de ler e evoluir.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'def testar_link():\n    print("Link principal estável")\n\ntestar_link()',
                },
            ],
        },
    ],
}