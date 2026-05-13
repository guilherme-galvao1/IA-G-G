from sentence_transformers import (
    SentenceTransformer
)

model = SentenceTransformer(
    "intfloat/multilingual-e5-small"
)


def gerar_embedding(
    texto,
    tipo="passage"
):

    texto = texto.strip()

    texto = f"{tipo}: {texto}"

    return model.encode(
        texto,
        convert_to_tensor=True,
        normalize_embeddings=True
    )
