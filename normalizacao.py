from unidecode import unidecode

import re

NEGACOES = [
    "nao tenho",
    "nao possuo",
    "sem experiencia",
    "nunca utilizei",
    "nao conheco"
]


def normalizar_texto(texto):

    if texto is None:
        return ""

    texto = str(texto).lower()

    texto = unidecode(texto)

    texto = re.sub(r"\s+", " ", texto)

    texto = texto.strip()

    return texto


def possui_negacao(
    texto,
    termo
):

    texto = normalizar_texto(texto)

    termo = normalizar_texto(termo)

    for negacao in NEGACOES:

        padrao = (
            f"{negacao}.*{termo}"
        )

        if re.search(
            padrao,
            texto
        ):
            return True

    return False
