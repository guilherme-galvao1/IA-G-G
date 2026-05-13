SINONIMOS = {
    "pacote office":[
        "excel",
        "word",
        "powerpoint"
    ],
    "power bi":[
        "bi",
        "dax",
        "powerquery",
        "dashboard",
        "business inteligence",
        "microsoft bi"
    ],
    "excel":[
        "vba",
        "tabela dinamica",
        "power query",
        "procv"
    ]
}

def expandir_sinonimos(
    texto
):

    texto = normalizar_texto(texto)

    expansoes = []

    for skill, sinonimos in SINONIMOS.items():

        for sinonimo in sinonimos:

            if sinonimo in texto:
                expansoes.append(skill)

    return (
        texto +
        " " +
        " ".join(expansoes)
    )
