import streamlit as st
import pandas as pd
import os


opcion = st.sidebar.radio(
    "Navigation",
    ["Registrar", "Consultar"]
)

if opcion == "Registrar":
        st.title("Registrar un libro")
        st.write("Por favor ingrese el nombre del libro que desea vender, el autor del libro y estado del libro ")
        #form
        with st.form("registration_form", clear_on_submit=True):
            titulo = st.text_input("Título del Libro: ")
            autor = st.text_input("Autor del Libro: ")
            precio = st.number_input("Precio: ")
            estado = st.selectbox("Estado del Libro:", ["Verde", "Amarillo", "Rojo"])
            st.write("Verde = En perfecto estado")
            st.write("Amarillo = En buen estado")
            st.write("Rojo = Estado defectuoso")


            submit = st.form_submit_button("Submit")
            #guardar la data en txt file

            #error handlers
            if submit: 
                if not titulo or not autor or not precio or not estado:
                    st.error("Por favor ingrese su información completa.")
                else: 
                    with open("libros_en_venta.txt", "a", encoding="utf-8") as f:
                        f.write(f"{titulo}|{autor}|{precio}|{estado}\n")
                    st.success(f"Se ha registrado el libro que desea vender")




elif opcion == "Consultar":
    st.title("Libros en venta")

    if not os.path.exists("libros_en_venta.txt"):   
         st.info("Todavía no hay libros registrados! ")

    else:
        libros = []
        with open("libros_en_venta.txt", "r", encoding="utf-8") as f:
            for linea in f:
                partes = linea.strip().split("|")
                if len(partes) == 4:
                    libros.append({
                        "Título": partes[0],
                        "Autor": partes[1],
                        "Precio": partes[2],
                        "Estado": partes[3]
                    })

        if libros: 
            df = pd.DataFrame(libros)
            st.dataframe(df, hide_index=True)

        else: 
            st.info("Todavía no hay libros registrados! ")
