from sentence_transformers import util

from embeddings import (
    gerar_embedding
)

from sinonimos import (
    expandir_sinonimos
)

from normalizacao import (
    normalizar_texto,
    possui_negacao
)


def calcular_match_requisitos(
    texto_candidato,
    requisitos,
    threshold=0.65
):

    if not requisitos:
        return 1, []

    texto_candidato = (
        expandir_sinonimos(
            texto_candidato
        )
    )

    embedding_candidato = (
        gerar_embedding(
            texto_candidato,
            tipo="passage"
        )
    )

    total_matches = 0

    detalhes = []

    for requisito in requisitos:

        requisito_norm = (
            normalizar_texto(
                requisito
            )
        )

        if possui_negacao(
            texto_candidato,
            requisito_norm
        ):

            detalhes.append({

                "requisito":
                requisito,

                "score":
                0,

                "match":
                False,

                "motivo":
                "negacao_detectada"
            })

            continue

        embedding_req = (
            gerar_embedding(
                requisito_norm,
                tipo="query"
            )
        )

        score = util.cos_sim(
            embedding_req,
            embedding_candidato
        ).item()

        score = max(0, score)

        match = score >= threshold

        if match:
            total_matches += 1

        detalhes.append({

            "requisito":
            requisito,

            "score":
            round(score * 100, 2),

            "match":
            match
        })

    score_final = (
        total_matches /
        len(requisitos)
    )

    return (
        score_final,
        detalhes
    )
