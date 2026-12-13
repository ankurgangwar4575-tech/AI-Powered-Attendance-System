import streamlit as st


def style_base_home():
    st.markdown(
        """
        <style>
            .stApp {
                background:
                    radial-gradient(ellipse at 50% 14%, rgba(255,255,255,.28) 0%, rgba(255,255,255,0) 35%),
                    radial-gradient(ellipse at 8% 92%, rgba(235,70,158,.18) 0%, rgba(235,70,158,0) 38%),
                    linear-gradient(135deg, #4654e8 0%, #5865f2 48%, #7480ff 100%) !important;
                background-attachment: fixed !important;
            }
            [data-testid="stMain"] {
                background: transparent !important;
            }
            .stApp div[data-testid="stColumn"] {
                background: linear-gradient(145deg, rgba(245,246,255,.96), rgba(218,223,255,.94)) !important;
                border: 1px solid rgba(255,255,255,.72) !important;
                border-radius: 2.5rem !important;
                padding: 2.5rem !important;
                box-shadow: 0 18px 45px rgba(26,35,130,.18) !important;
            }
            .stApp div[data-testid="stColumn"] h1,
            .stApp div[data-testid="stColumn"] h2,
            .stApp div[data-testid="stColumn"] h3 {
                color: #171717 !important;
                -webkit-text-fill-color: #171717 !important;
            }
        </style>     
                """,
        unsafe_allow_html=True,
    )


def style_base_dashboard():
    st.markdown(
        """
        <style>
            .stApp {
                background:
                    radial-gradient(ellipse at 12% 8%, rgba(255,255,255,.52) 0%, rgba(255,255,255,0) 38%),
                    radial-gradient(ellipse at 92% 88%, rgba(88,101,242,.28) 0%, rgba(88,101,242,0) 42%),
                    linear-gradient(135deg, #d6d9fb 0%, #c7ccf5 48%, #b8c0f0 100%) !important;
                background-attachment: fixed !important;
            }
            [data-testid="stMain"] {
                background: transparent !important;
            }
            [data-testid="stMainBlockContainer"] {
                position: relative;
                z-index: 1;
            }
            [data-testid="stAppViewContainer"], [data-testid="stMain"],
            [data-testid="stMainBlockContainer"] {
                color-scheme: light !important;
                --text-color: #171717 !important;
                --background-color: #d6d9fb !important;
                --secondary-background-color: #f5f6ff !important;
            }
            [data-testid="stMainBlockContainer"] h1,
            [data-testid="stMainBlockContainer"] h2,
            [data-testid="stMainBlockContainer"] h3,
            [data-testid="stMainBlockContainer"] label,
            [data-testid="stMainBlockContainer"] [data-testid="stWidgetLabel"] {
                color: #171717 !important;
                -webkit-text-fill-color: #171717 !important;
            }
            [data-testid="stMainBlockContainer"] input,
            [data-testid="stMainBlockContainer"] textarea,
            [data-testid="stMainBlockContainer"] [data-baseweb="input"] input,
            [data-testid="stMainBlockContainer"] [data-baseweb="textarea"] textarea {
                color: #334155 !important;
                -webkit-text-fill-color: #334155 !important;
                background-color: #ffffff !important;
            }
            [data-testid="stMainBlockContainer"] [data-baseweb="select"] > div {
                background: #ffffff !important;
                border: 1px solid #cbd5e1 !important;
                border-radius: 0.75rem !important;
                box-shadow: none !important;
            }
            [data-testid="stMainBlockContainer"] [data-baseweb="select"] input,
            [data-testid="stMainBlockContainer"] [data-baseweb="select"] [role="combobox"],
            [data-testid="stMainBlockContainer"] [data-baseweb="select"] span {
                color: #334155 !important;
                -webkit-text-fill-color: #334155 !important;
            }
            [data-testid="stMainBlockContainer"] [data-baseweb="select"] svg {
                fill: #5865F2 !important;
                color: #5865F2 !important;
            }
            [data-testid="stMainBlockContainer"] [data-baseweb="select"] button {
                background: #ffffff !important;
                color: #5865F2 !important;
                border: 0 !important;
                border-radius: 0 0.75rem 0.75rem 0 !important;
                box-shadow: none !important;
                padding: 0 0.75rem !important;
                transform: none !important;
            }
            [data-testid="stMainBlockContainer"] [data-testid="stSelectbox"] button,
            [data-testid="stMainBlockContainer"] [data-testid="stTextInput"] button,
            [data-testid="stMainBlockContainer"] [data-baseweb="select"] button,
            [data-testid="stMainBlockContainer"] [data-baseweb="input"] button {
                border-radius: 0 !important;
            }
            [data-testid="stMainBlockContainer"] [data-testid="stTextInput"] [data-baseweb="input"] {
                overflow: hidden !important;
                border-radius: 0.75rem !important;
            }
            [data-testid="stMainBlockContainer"] [data-testid="stTextInput"] [data-baseweb="input"] button {
                height: auto !important;
                min-height: 100% !important;
                align-self: stretch !important;
                margin: 0 !important;
                border-radius: 0 !important;
                background: transparent !important;
                color: #5865F2 !important;
                padding-top: 0 !important;
                padding-bottom: 0 !important;
                transform: none !important;
            }
            [data-testid="stMainBlockContainer"] [data-testid="stTextInput"] button[aria-label*="Show"],
            [data-testid="stMainBlockContainer"] [data-testid="stTextInput"] button[aria-label*="Hide"] {
                background: transparent !important;
                color: #5865F2 !important;
                box-shadow: none !important;
            }
            [data-testid="stMainBlockContainer"] [data-baseweb="select"] button:hover,
            [data-testid="stMainBlockContainer"] [data-baseweb="select"] button:active {
                background: #f1f3ff !important;
                transform: none !important;
            }
            [data-testid="stMainBlockContainer"] input::placeholder,
            [data-testid="stMainBlockContainer"] textarea::placeholder {
                color: #64748b !important;
                -webkit-text-fill-color: #64748b !important;
                opacity: 1 !important;
            }
        </style>     
                """,
        unsafe_allow_html=True,
    )


def style_base_layout():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap'); 
          
            #MainMenu, footer, header{
                visibility:hidden;
            }
            .block-container{
                padding-top:1.5rem !important;
            }
            h1{
                font-family:'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:  1.2 !important;
                margin-bottom: 0rem !important;
                color: black !important;
            }
            h2{
                font-family:'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height:  0.9 !important;
                margin-bottom: 0rem !important;
                # color: black !important;
            }
            h3, h4, p{
                font-family: 'Outfit', sans-serif !important;
            }
            button{
                border-radius: 1.5rem !important;
                background:#5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                
            }
            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background:#EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                
            }
            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background:black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;  
            }
            
            # button:hover{
            #     transform: scale(1.02)
            # }
            button:active{
                transform: scale(0.95)
            }
        </style>     
                """,
        unsafe_allow_html=True,
    )
