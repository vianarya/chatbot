import streamlit as st
import json

# Konfigurasi Halaman
st.set_page_config(page_title="McD AI Assistant", page_icon="🍔")

# 1. Load Data
def load_data():
    with open('mcd_data.json', 'r') as file:
        return json.load(file)

data = load_data()

# 2. Fungsi Logika Chatbot
def get_response(user_input):
    user_input = user_input.lower()
    
    # Cek Lokasi
    if any(keyword in user_input for keyword in ["lokasi", "cabang", "alamat", "dimana"]):
        for loc in data['lokasi']:
            if loc['kota'].lower() in user_input:
                cabang_list = ", ".join(loc['cabang'])
                return f"Di kota **{loc['kota']}**, McDonald's tersedia di: {cabang_list}."
        
        cities = [l['kota'] for l in data['lokasi']]
        return f"Kami memiliki cabang di: **{', '.join(cities)}**. Anda ingin tahu lokasi di kota mana?"

    # Cek Harga Menu
    for item in data['menu']:
        if item['nama'].lower() in user_input:
            return f"Harga **{item['nama']}** adalah **Rp{item['harga']:,}**."

    # Respons Default
    if "halo" in user_input or "hi" in user_input:
        return "Halo! I'm Lovin' It! 🍟 Ada yang bisa saya bantu terkait menu, harga, atau lokasi?"
    
    return "Maaf, saya tidak mengerti. Coba tanya: 'Harga Big Mac' atau 'Lokasi McD di Bandung'."

# --- TAMPILAN STREAMLIT ---
st.title("🍔 McD Generative AI Chatbot")
st.markdown("Selamat datang di asisten virtual McDonald's Indonesia.")

# Inisialisasi Riwayat Chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Menampilkan Riwayat Chat
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input Chat
if prompt := st.chat_input("Tanya harga menu atau lokasi..."):
    # Tampilkan pesan user
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Ambil respons bot
    response = get_response(prompt)

    # Tampilkan pesan bot
    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})