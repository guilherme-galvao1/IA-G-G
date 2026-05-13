from sentence_transformers import util

from embeddings import (
    gerar_embedding
)


def calcular_score_semantico(
    texto_vaga,
    texto_candidato
):

    emb_vaga = gerar_embedding(
        texto_vaga,
        tipo="query"
    )

    emb_candidato = gerar_embedding(
        texto_candidato,
        tipo="passage"
    )

    score = util.cos_sim(
        emb_vaga,
        emb_candidato
    ).item()

    return max(0, score)
