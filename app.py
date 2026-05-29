import streamlit as st
import json

# 1. Configuração inicial da página
st.set_page_config(
    page_title="DR Engenharia",
    page_icon="🏗️",
    layout="centered"
)

# 2. Carregar os dados de texto
with open("dados.json", "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)

# 3. Cabeçalho Principal
st.title(f"🏢 {dados['nome_empresa']}")
st.subheader(dados['slogan'])
st.divider()

# 4. Seção "Sobre Nós"
st.header("Sobre a Empresa")
st.write(dados['sobre'])
st.write("---")

# 5. Seção de Serviços (Com visual moderno em colunas)
st.header("Nossos Serviços")
col1, col2, col3 = st.columns(3)

with col1:
    st.info(f"💧 **{dados['servicos'][0]}**")
with col2:
    st.error(f"🔥 **{dados['servicos'][1]}**") # Vermelho para incêndio
with col3:
    st.success(f"📋 **{dados['servicos'][2]}**")

st.write("---")

# 6. Rodapé / Contato
st.header("Fale Conosco")
st.write(f"📍 **Endereço:** {dados['endereco']}")
st.write(f"📞 **Telefone / WhatsApp:** {dados['telefone']}")
st.write(f"✉️ **E-mail:** {dados['email']}")

st.caption("© 2026 DR Engenharia. Todos os direitos reservados.")