import streamlit as st


def style_base_home():
    st.markdown(
        """
        <style>
                .stApp{
                    background:#5865F2 !important;
                }
                .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
                    border-radius: 5rem !important;
                    padding: 2.5rem !important;
                }
        </style>     
                """,
        unsafe_allow_html=True,
    )


def style_base_dashboard():
    st.markdown(
        """
        <style>
                .stApp{
                    background:#E0E3FF !important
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
          
            /*Hide top bar of st*/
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
                transform: scale(1.05)
            }
            button:active{
                transform: scale(0.95)
            }
        </style>     
                """,
        unsafe_allow_html=True,
    )
