# -*- coding: utf-8 -*-
"""Fase 2: Crachá do Operador — Variável (=) na reconstrução do Setor Zero."""
import ast


def _tem_atribuicao_variavel(arvore, nome_var):
    return any(
        isinstance(no, ast.Assign)
        and any(isinstance(alvo, ast.Name) and alvo.id == nome_var for alvo in no.targets)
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
    if not _tem_atribuicao_variavel(arvore, "operador"):
        return "Crie uma variável chamada operador usando o sinal de igual (=)."
    valor = env.get("operador")
    if not isinstance(valor, str) or not valor.strip():
        return "Guarde um nome ou codinome em texto dentro da variável operador."
    return None


def _verificar_m2(arvore, saida, env, ini):
    valor = env.get("operador")
    if not isinstance(valor, str) or not valor.strip():
        return "Mantenha a variável operador preenchida com um texto antes de imprimir."
    linhas = [linha.strip() for linha in saida.splitlines() if linha.strip()]
    if not _tem_print(arvore) or not linhas:
        return "Use print(...) para mostrar a identificação do operador no painel."
    return None


FASE = {
    "numero": 2,
    "titulo": "Crachá do Operador",
    "boas_vindas_aria": (
        "Capítulo 1 — O Blecaute: Os postes Norte acenderam, mas a central de controle "
        "pede a identificação de quem está operando o console antes de liberar novos blocos."
    ),
    "regras_ast": [
        ["Variável (=)", "Guarde um valor em operador para registrar quem está no comando."],
        ["print(...)", "Exiba informações no painel do terminal."],
        ["Sem exec/eval", "Validação segura pela árvore sintática (AST)."],
    ],
    "missoes": [
        {
            "titulo": "Registrar Identidade no Console",
            "objetivo": "Crie a variável operador com um texto usando o sinal de igual (=).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 15,
            "sucesso": (
                "A central reconheceu o crachá do operador e liberou o acesso ao painel "
                "da Praça Central! Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva o nome da variável à esquerda, o sinal = no meio e o texto entre aspas à direita.",
                "Você pode usar seu nome ou um codinome criativo.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: O Portão do Centro de Controle",
                    "paragrafos": [
                        "A porta blindada da sala de comando se destrava parcialmente, mas um aviso pisca na tela pedindo o nome do responsável pelo turno.",
                        "ARIA aproxima a câmera do console: 'Guardar um dado em uma variável é como colocar uma etiqueta na memória para usar depois.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Crie a variável operador atribuindo um texto entre aspas com o sinal =.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'guia = "Patrulha Sul"\nprint(guia)',
                },
            ],
        },
        {
            "titulo": "Exibir Crachá na Tela",
            "objetivo": "Use print(...) para mostrar a identificação do operador na saída do terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "O nome do operador brilhou no telão da praça e ativou a iluminação "
                "do banco de praça! Energia atual: {energia}."
            ),
            "dicas": [
                "Passe a variável ou uma frase com o nome dentro de print(...).",
                "Lembre-se de que nomes de variáveis não levam aspas quando você chama o valor guardado.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Assinatura no Painel",
                    "paragrafos": [
                        "Com o dado salvo na memória, falta projetar o aviso na tela externa para confirmar que a estação tem dono.",
                        "ARIA diz: 'Agora junte o que você aprendeu na Fase 1 com a variável nova para deixar o registro visível.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Mantenha a variável operador e chame print(...) para exibir o registro na tela.",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'setor_apoio = "Oficina 02"\nprint("Ativo:", setor_apoio)',
                },
            ],
        },
    ],
}