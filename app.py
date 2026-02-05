import streamlit as st

st.title("Acceso privado")

CLAVE = "acceso123"

clave = st.text_input("Introduce la clave", type="password")

if clave == CLAVE:
    st.success("Acceso concedido")
    st.write("📘 Accede a tu libro aquí:")
    st.markdown("[👉 Descargar libro](https://drive.google.com/file/d/1INihtj3q66OTHJMU7IvnxfqjTOt97EvL/view?usp=sharing)")
else:
    if clave:
        st.error("Clave incorrecta")
