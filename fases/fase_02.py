# -*- coding: utf-8 -*-
"""Fase 2: Memória com Variáveis — Capítulo 2 da reconstrução."""


def _verificar_m1(arvore, saida, env, ini):
    if "setor" not in env:
        return "Crie a variável 'setor' usando o sinal de igual (=)."
    if not isinstance(env["setor"], str) or not env["setor"].strip():
        return "Atribua um texto não vazio à variável 'setor' (ex.: setor = \"Setor Zero\")."
    if saida.strip() != env["setor"].strip():
        return "Exiba o conteúdo da variável 'setor' usando print(setor)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if "baterias" not in env:
        return "Crie a variável 'baterias' com um número inteiro positivo."
    if isinstance(env["baterias"], bool) or not isinstance(env["baterias"], int) or env["baterias"] <= 0:
        return "Atribua um número inteiro maior que zero à variável 'baterias' (sem aspas)."
    if saida.strip() != str(env["baterias"]):
        return "Use print(baterias) para mostrar o número guardado na variável."
    return None


FASE = {
    "numero": 2,
    "titulo": "Memória com Variáveis",
    "boas_vindas_aria": (
        "Capítulo 2 — Os Registros Perdidos: Os postes acenderam, mas os computadores "
        "da usina esqueceram o nome do bairro e quantas baterias restaram. Vamos gravar "
        "essas informações na memória!"
    ),
    "regras_ast": [
        ["Atribuição (=)", "Guarda um valor em uma variável (ex.: nome = valor)."],
        ["print(variavel)", "Mostra o conteúdo da variável sem colocar o nome entre aspas."],
        ["Tipos corretos", "Textos usam aspas; números inteiros não usam aspas."],
    ],
    "missoes": [
        {
            "titulo": "Identificar o Setor",
            "objetivo": "Crie a variável setor com um nome em texto e exiba com print(setor).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 20,
            "sucesso": (
                "Identidade restaurada! O Painel Solar A reconheceu o território e abriu "
                "suas placas para a luz. Energia atual: {energia}."
            ),
            "dicas": [
                "Crie setor = \"...\" com o nome que você quiser dar ao setor.",
                "Na linha seguinte, chame print(setor) sem aspas ao redor da variável.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: O Painel Sem Nome",
                    "paragrafos": [
                        "Ao chegar à ala solar, você encontra o Painel Solar A travado em modo de segurança: o arquivo de identificação do setor foi apagado durante a queda de energia.",
                        "ARIA aponta para o banco de memória: 'Se criarmos a variável setor com um nome e imprimirmos seu valor, o painel destrava imediatamente.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Atribua um texto à variável setor e exiba esse valor usando print(setor).",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'distrito = "Distrito Norte"\nprint(distrito)',
                },
            ],
        },
        {
            "titulo": "Carga de Baterias",
            "objetivo": "Crie a variável baterias com um número inteiro positivo e exiba com print(baterias).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 25,
            "sucesso": (
                "Banco de baterias catalogado! O Painel Solar B entrou em sincronia e "
                "dobrou nossa reserva. Energia atual: {energia}."
            ),
            "dicas": [
                "Escreva baterias = 4 (ou outro número inteiro positivo) sem aspas.",
                "Em seguida, exiba o valor com print(baterias).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Contagem no Subsolo",
                    "paragrafos": [
                        "No subsolo da usina, os acumuladores estão carregados, mas o controlador central não sabe quantas baterias estão conectadas na linha.",
                        "ARIA alerta: 'Precisamos registrar esse número como inteiro, sem aspas, para que a usina possa fazer cálculos depois.'",
                    ],
                },
                {
                    "titulo": "O que fazer",
                    "paragrafos": [
                        "Crie a variável baterias com um número inteiro positivo e exiba com print(baterias).",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": "celulas = 6\nprint(celulas)",
                },
            ],
        },
    ],
}