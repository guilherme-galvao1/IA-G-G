from scoring import (
    calcular_score_semantico
)

from requisitos import (
    calcular_match_requisitos
)

from sinonimos import (
    expandir_sinonimos
)


def montar_texto_candidato(
    candidato
):

    experiencia = (
        expandir_sinonimos(
            candidato.get(
                "Experiencias",
                ""
            )
        )
    )

    ferramentas = (
        expandir_sinonimos(
            candidato.get(
                "Ferramentas",
                ""
            )
        )
    )

    formacao = f"""
    {candidato.get('Tecnico', '')}
    {candidato.get('Superior', '')}
    """

    contribuicoes = (
        candidato.get(
            "Contribuicoes",
            ""
        )
    )

    return {

        "experiencia":
        experiencia,

        "ferramentas":
        ferramentas,

        "formacao":
        formacao,

        "contribuicoes":
        contribuicoes
    }


def processar_ranking(
    data
):

    vaga = data.get(
        "vaga",
        {}
    )

    candidatos = data.get(
        "candidatos",
        []
    )

    nome_vaga = vaga.get(
        "nome_vaga",
        ""
    )

    descricao = vaga.get(
        "descricao",
        ""
    )

    requisitos_obrigatorios = vaga.get(
        "requisitos_obrigatorios",
        []
    )

    requisitos_desejaveis = vaga.get(
        "requisitos_desejaveis",
        []
    )

    resultados = []

    for candidato in candidatos:

        textos = (
            montar_texto_candidato(
                candidato
            )
        )

        score_experiencia = (
            calcular_score_semantico(
                descricao,
                textos["experiencia"]
            )
        )

        score_ferramentas = (
            calcular_score_semantico(

                " ".join(
                    requisitos_obrigatorios
                ),

                textos["ferramentas"]
            )
        )

        score_formacao = (
            calcular_score_semantico(
                nome_vaga,
                textos["formacao"]
            )
        )

        (
            score_obrigatorios,
            detalhes_obrigatorios

        ) = calcular_match_requisitos(

            textos["experiencia"] +
            " " +
            textos["ferramentas"],

            requisitos_obrigatorios
        )

        (
            score_desejaveis,
            detalhes_desejaveis

        ) = calcular_match_requisitos(

            textos["experiencia"] +
            " " +
            textos["ferramentas"],

            requisitos_desejaveis
        )

        penalidade = 0

        if score_obrigatorios < 0.5:
            penalidade = 0.15

        score_final = (

            score_experiencia * 0.35 +

            score_ferramentas * 0.30 +

            score_formacao * 0.10 +

            score_obrigatorios * 0.20 +

            score_desejaveis * 0.05

        ) - penalidade

        score_final = max(
            0,
            score_final
        )

        resultados.append({

            "Nome":
            candidato.get(
                "Nome",
                ""
            ),

            "Email":
            candidato.get(
                "Email",
                ""
            ),

            "score_final":
            round(
                score_final * 100,
                2
            ),

            "score_experiencia":
            round(
                score_experiencia * 100,
                2
            ),

            "score_ferramentas":
            round(
                score_ferramentas * 100,
                2
            ),

            "score_formacao":
            round(
                score_formacao * 100,
                2
            ),

            "score_obrigatorios":
            round(
                score_obrigatorios * 100,
                2
            ),

            "score_desejaveis":
            round(
                score_desejaveis * 100,
                2
            ),

            "penalidade":
            penalidade,

            "detalhes_obrigatorios":
            detalhes_obrigatorios,

            "detalhes_desejaveis":
            detalhes_desejaveis
        })

    resultados = sorted(

        resultados,

        key=lambda x: x[
            "score_final"
        ],

        reverse=True
    )

    return {

        "vaga":
        nome_vaga,

        "total_candidatos":
        len(resultados),

        "ranking":
        resultados
    }
