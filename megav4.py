import streamlit as st
import random
import urllib.parse
from collections import Counter
import pandas as pd

# --- 1. CONFIGURAÇÃO E ESTILO ---
st.set_page_config(page_title="Mega Blindada V3", page_icon="🍀", layout="wide")

st.markdown("""
    <style>
    .bolinha {
        display: inline-block; width: 42px; height: 42px; line-height: 42px;
        border-radius: 50%; background-color: #209869; color: white;
        text-align: center; font-weight: bold; font-size: 16px; margin: 4px;
        border: 2px solid #145d41; box-shadow: 1px 1px 3px rgba(0,0,0,0.3);
    }
    .card-jogo {
        background-color: #f8f9fa; padding: 15px; border-radius: 12px;
        margin-bottom: 15px; border-left: 6px solid #d4a017;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 2. HISTÓRICO E FILTROS (Mantendo a inteligência) ---
historico_sorteios = [
    {"concurso": 2810, "data": "21/12/2025", "dezenas": [4, 12, 32, 45, 49, 58]},
    {"concurso": 2809, "data": "18/12/2025", "dezenas": [1, 15, 23, 33, 42, 50]},
    {"concurso": 2808, "data": "16/12/2025", "dezenas": [10, 22, 35, 44, 51, 60]},
    {"concurso": 2807, "data": "13/12/2025", "dezenas": [5, 18, 27, 40, 48, 59]},
    {"concurso": 2806, "data": "11/12/2025", "dezenas": [2, 11, 28, 37, 43, 55]}
]
ultimos_5 = [s["dezenas"] for s in historico_sorteios]

def gerar_jogo_blindado():
    viciados = set([n for s in ultimos_5 for n in s])
    while True:
        jogo = sorted(random.sample([n for n in range(1,61) if n%2==0], 3) + 
                      random.sample([n for n in range(1,61) if n%2!=0], 3))
        soma = sum(jogo)
        # Filtros básicos de segurança
        if not (150 <= soma <= 220): continue
        if any(q > 2 for q in Counter([n % 10 for n in jogo]).values()): continue # Finais iguais
        if len([n for n in jogo if n not in viciados]) < 3: continue # Memória
        
        status = "⭐ EXCELENTE" if 170 <= soma <= 195 else "✅ BOM"
        dist = f"{len([n for n in jogo if n <= 30])}L/{len([n for n in jogo if n > 30])}H"
        return jogo, soma, dist, status

# --- 3. INTERFACE ---
st.title("💰 Mega Blindada - Enviar p/ WhatsApp")

col_gen, col_hist = st.columns([1.1, 0.9])

if 'jogos_gerados' not in st.session_state:
    st.session_state.jogos_gerados = []

with col_gen:
    qtd = st.slider("Quantos jogos?", 1, 15, 6)
    if st.button("🍀 Gerar e Preparar Mensagem"):
        st.balloons()
        st.session_state.jogos_gerados = [gerar_jogo_blindado() for _ in range(qtd)]

    if st.session_state.jogos_gerados:
        texto_whatsapp = "🍀 *MEUS JOGOS MEGA SENA* 🍀\n\n"
        
        for i, (jogo, soma, dist, status) in enumerate(st.session_state.jogos_gerados):
            jogo_str = "- ".join(f"{n:02d}" for n in jogo)
            texto_whatsapp += f"*Jogo {i+1}:* {jogo_str}\n(Soma: {soma} | {status})\n\n"
            
            bolinhas_html = "".join([f'<div class="bolinha">{n:02d}</div>' for n in jogo])
            st.markdown(f'<div class="card-jogo"><strong>{status}</strong><br>{bolinhas_html}</div>', unsafe_allow_html=True)
        
        # Botão do WhatsApp
        texto_url = urllib.parse.quote(texto_whatsapp)
        link_wp = f"https://wa.me/?text={texto_url}"
        
        st.markdown(f"""
            <a href="{link_wp}" target="_blank" style="text-decoration:none;">
                <button style="width:100%; background-color:#25D366; color:white; border:none; padding:12px; border-radius:10px; font-weight:bold; cursor:pointer;">
                    📲 Enviar Jogos para o WhatsApp
                </button>
            </a>
        """, unsafe_allow_html=True)

with col_hist:
    st.subheader("📊 Histórico Base")
    st.table(pd.DataFrame(historico_sorteios))
