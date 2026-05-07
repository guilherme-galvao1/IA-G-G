import pandas as pd
import numpy as np
import streamlit as st
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from keybert import KeyBERT

st.set_page_config(page_title="Triagem de Curriculos - G&G", layout="wide")

st.title("Triagem de Currículos")

# ----- Modelos de IA -----
@st.cache_resource
def load_models():
  model = SentenceTransformer("all-MiniLM-L6-v2")
  kw_model = KeyBERT()
  return model, kw_model

model, kw_model = load_models()

# ----- Funções de processamento de dados -----
def extrair_skills(texto_vaga, top_n=10):
  keywords = kw_model.extract_keywords(
    texto_vaga,
    keyphrase_ngram_range=(1,2),
    stop_words="portuguese",
    top_n=top_n
  )
  return [kw[0] for kw in keywords]

def criar_texto_candidatos(df):
  colunas = df.columns[9:]
  return df[colunas].astype(str).agg(" ".join, axis=1)

def classificar_candidatos(score):
  if score >= 0.7:
    return "Forte ✔"
  elif score >= 0.5:
    return "Médio ⚠"
  else:
    return "Baixo ❌"

def calcular_similaridade(texto_vaga, textos_candidatos):
  skills = extrair_skills(texto_vaga)

  emb_skills = model.encode(skills)
  emb_candidatos = model.encode(textos_candidatos.tolist())

  resultados = []

  for i, emb_cand in enumerate(emb_candidatos):
    similaridade = cosine_similarity(
      emb_skills, emb_cand.reshape(1, -1)).flatten()

    score = np.mean(similaridade)

    detalhes = []
    for skill, sim in zip(skills, similaridade):
      nivel = classificar_candidatos(sim)
      detalhes.append(f"{skills}: {nivel} ({sim:.2f})")

    resultados.append({
      "score": score,
      "detalhes": detalhes
    })

  return resultados, skills

st.header("Upload de Dados")

arquivo = st.file_uploader("Faça o upload do arquivo",type=["csv", "xlsx"])

df = None

if arquivo:
  if arquivo.name.endswith(".csv"):
    df = pd.read_csv(arquivo)
  elif arquivo.name.endswith(".xlsx"):
    df = pd.read_excel(arquivo)
  else:
     st.error("Formato de arquivo não suportado")

  st.success("Arquivo carregado com sucesso!")
  st.write("Prévia dos dados:")
  st.dataframe(df.head())

st.header("Informações da Vaga")

nome_vaga = st.text_input("Nome da Vaga:")

descricao_vaga = st.text_area("Descrição da Vaga:", height=500)

if df is not None and st.button("Calcular Matching de Candidatos"):
  if not nome_vaga or not descricao_vaga:
    st.error("Por favor, preencha todos os campos")
  else:
    texto_vaga = nome_vaga + " " + descricao_vaga
    texto_candidatos = criar_texto_candidatos(df)
    resultados, skills = calcular_similaridade(texto_vaga, texto_candidatos)

    df_resultado = df.sort_values(by="score", ascending=False)

    st.subheader("Skills Extraídas")
    st.write(skills)

    st.subheader("Ranking de Candidatos")
    st.dataframe(df_resultado, use_container_width=True)
