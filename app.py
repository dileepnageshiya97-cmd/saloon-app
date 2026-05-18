import streamlit as st
import urllib.parse

# 1. Page Configuration (App ka Look set karne ke liye)
st.set_page_config(
    page_title="Smart Saloon App", 
    page_icon="💈", 
    layout="centered"
)

# App ka Title aur Header
st.markdown("<h1 style='text-align: center; color: #2c3e50;'>💈 Smart Saloon</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #7f8c8d;'>Token & Free WhatsApp System</p>", unsafe_allow_html=True)
st.markdown("---")

# 2. Data Store Karne Ke Liye (Session State)
if 'total_tokens' not in st.session_state:
    st.session_state.total_tokens = 0
if 'current_customer' not in st.session_state:
    st.session_state.current_customer = 0
if 'waiting_list' not in st.session_state:
    st.session_state.waiting_list = []

# 3. LIVE DISPLAY (Bada Box jo counter par dikhega)
st.markdown(
    f"""
    <div style='background-color: #e74c3c; padding: 20px; border-radius: 10px; text-align: center; color: white;'>
        <span style='font-size: 18px; font-weight: bold;'>SEAT PAR HAIN</span><br>
        <span style='font-size: 50px; font-weight: bold;'>Token #{st.session_state.current_customer}</span>
    </div>
    """, 
    unsafe_allow_html=True
)

# Waiting Counter
st.write("")
st.metric(label="Line Mein Total Log Waiting Hain:", value=len(st.session_state.waiting_list))
st.markdown("---")

# 4. INPUT SECTION (Mobile Number daalne ke liye)
st.markdown("### 🎫 Naya Token Katein")
phone_input = st.text_input("Customer Ka WhatsApp Number (Country Code ke sath)", value="+91")

# Buttons ke liye side-by-side columns
col1, col2 = st.columns(2)

with col1:
    # --- BUTTON 1: TOKEN GENERATE KAREIN ---
    if st.button("🎫 Naya Token", use_container_width=True, type="secondary"):
        # Phone number validation check
        if len(phone_input) < 13 or not phone_input.startswith("+91"):
            st.error("⚠️ Kripya sahi number daalein (Example: +919876543210)")
        else:
            # Token number badhana
            st.session_state.total_tokens += 1
            token_no = st.session_state.total_tokens
            
            # List me token aur number jodna
            st.session_state.waiting_list.append((token_no, phone_input))
            
            # WhatsApp Message Text taiyar karna
            message = f"💈 *Apna Saloon* 💈\n\nWelcome! Aapka Token book ho gaya hai.\n🎫 *Token Number:* #{token_no}\n\nKripya apni baari ka intezar karein. 🙏"
            
            # Text ko link-friendly format me encode karna
            encoded_message = urllib.parse.quote(message)
            # Free WhatsApp Intent Link
            whatsapp_url = f"https://api.whatsapp.com/send?phone={phone_input}&text={encoded_message}"
            
            # Success Alert aur WhatsApp Send Button dikhana
            st.success(f"🎉 Token #{token_no} Register Hua!")
            st.link_button("💬 WhatsApp Par Bhejein", whatsapp_url, type="primary", use_container_width=True)

with col2:
    # --- BUTTON 2: AGLA CUSTOMER (NEXT) ---
    if st.button("🔔 Agla Customer (Next)", use_container_width=True):
        if st.session_state.waiting_list:
            # Line se agle bande ko nikalna
            next_cust = st.session_state.waiting_list.pop(0)
            st.session_state.current_customer = next_cust[0]
            st.rerun() # Screen refresh karna
        else:
            st.warning("❌ Line me koi nahi hai!")

# 5. WAITING LIST STATUS (Niche bache hue tokens dikhane ke liye)
st.markdown("---")
st.markdown("#### 🕒 Line Mein Bache Hue Tokens:")
if st.session_state.waiting_list:
    tokens_only = [f"#{t[0]}" for t in st.session_state.waiting_list]
    st.write(", ".join(tokens_only))
else:
    st.write("Abhi line khali hai.")