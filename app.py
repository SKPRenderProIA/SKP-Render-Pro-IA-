import streamlit as st
import google.generativeai as genai
from PIL import Image

# --- SEU PROMPT DAS 45 CAMADAS (COLE AQUI DEPOIS) ---
SYSTEM_PROMPT = "Você é um motor de renderização fotorrealista. Receba o print e gere a imagem via Nano Banana."

# --- BANCO DE DADOS DE CLIENTES (ADICIONE NOVOS AQUI) ---
CLIENTES = {
    "Rafael Assis": "101020",
    "Cliente01": "senha123",
    "Cliente02": "senha456"
}

st.set_page_config(page_title="SKP Render Pro IA", page_icon="🏢")

if 'logado' not in st.session_state:
    st.session_state.logado = False

# TELA DE LOGIN
if not st.session_state.logado:
    st.title("🔒 Login - SKP Render Pro")
    user = st.text_input("Usuário")
    pw = st.text_input("Senha", type="password")
    if st.button("Entrar"):
        if user in CLIENTES and CLIENTES[user] == pw:
            st.session_state.logado = True
            st.rerun()
        else:
            st.error("Credenciais inválidas")
else:
    # TELA DO APP APÓS LOGIN
    st.title("🟢 Sistema Ativo")
    # AQUI VAI O RESTO DO CÓDIGO DE RENDER...
    st.write("Bem-vindo! O sistema de render está pronto.")
    if st.button("Sair"):
        st.session_state.logado = False
        st.rerun()
