import streamlit as st


opcion = st.sidebar.radio(
    "Navigation",
    ["Registrar", "Consultar"]
)

if opcion == "Registrar":
    st.title("Registrarse")
    st.write("Por favor ingrese su nombre, ID de Estudiante y correo electrónico ")
    #form
    with st.form("registration_form", clear_on_submit=True):
        nombre = st.text_input("Nombre: ")
        id = st.text_input("ID de Estudiante: ")
        correo = st.text_input("Correo electrónico: ")

        submit = st.form_submit_button("Submit")
        #error handlers
        if submit: 
            if not nombre or not id or not correo:
                st.error("Por favor ingrese su información completa.")
            elif id != int:
                st.error("Formato inválido! Su ID debe ser una secuencia numeral de 9 dígitos.")
            else: 
                st.success(f"Se ha registrado correctamente! Bienvenido/a {nombre} a la Biblioteca virtual! ")

