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
                font-family: 'Outit', sans-serif !important;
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
            
            button:hover{
                transform: scale(1.02)
            }
            button:active{
                transform: scale(0.95)
            }
        </style>     
                """,
        unsafe_allow_html=True,
    )
