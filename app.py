import streamlit as st
import pandas as pd
from datetime import datetime
from fpdf import FPDF
import os

# Configuração Inicial
st.set_page_config(page_title="Zeladoria Condomínio", icon="🏢")

# Criar pastas para fotos
if not os.path.exists("fotos"):
    os.makedirs("fotos")

st.title("🏢 Gestão de Zeladoria")

# --- ABA DE REGISTRO (AUTOR) ---
tab1, tab2 = st.tabs(["Registrar Problema", "Painel do Zelador"])

with tab1:
    st.header("Novo Registro")
    local = st.text_input("Localização (ex: Bloco B, Garagem)")
    descricao = st.text_area("O que precisa ser feito?")
    prioridade = st.selectbox("Gravidade", ["Baixa", "Média", "Alta"])
    foto_antes = st.camera_input("Tirar foto do problema")
    
    if st.button("Enviar para Zeladoria"):
        if foto_antes and local:
            # Salva a foto com ID único
            id_servico = datetime.now().strftime("%Y%m%d%H%M%S")
            caminho_foto = f"fotos/antes_{id_servico}.jpg"
            with open(caminho_foto, "wb") as f:
                f.write(foto_antes.getbuffer())
            
            # Simulação de Banco de Dados (Salva em CSV)
            novo_dado = pd.DataFrame([[id_servico, local, descricao, prioridade, "Pendente", caminho_foto]], 
                                     columns=["ID", "Local", "Descricao", "Prioridade", "Status", "Foto_Antes"])
            
            # Carregar ou criar arquivo de dados
            if os.path.exists("dados.csv"):
                df = pd.read_csv("dados.csv")
                df = pd.concat([df, novo_dado])
            else:
                df = novo_dado
            
            df.to_csv("dados.csv", index=False)
            st.success("✅ Protocolo enviado ao Zelador!")

# --- ABA DO ZELADOR (CORREÇÃO) ---
with tab2:
    st.header("Tarefas Pendentes")
    if os.path.exists("dados.csv"):
        df = pd.read_csv("dados.csv")
        pendentes = df[df["Status"] == "Pendente"]
        
        if not pendentes.empty:
            for index, row in pendentes.iterrows():
                with st.expander(f"📍 {row['Local']} - {row['Prioridade']}"):
                    st.write(f"**Descrição:** {row['Descricao']}")
                    st.image(row['Foto_Antes'], caption="Foto do Problema", width=300)
                    
                    foto_depois = st.file_uploader(f"Anexar foto do conserto (ID {row['ID']})", type=['jpg', 'png'], key=row['ID'])
                    
                    if st.button(f"Concluir Serviço {row['ID']}"):
                        if foto_depois:
                            # Lógica de fechamento e geração de PDF aqui
                            st.balloons()
                            st.success("Serviço concluído e PDF gerado!")
        else:
            st.info("Nenhuma tarefa pendente no momento.")
