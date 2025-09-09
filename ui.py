
def mostrar_menu():
    print("\n--- CONSULTA DE PROPIEDADES EDÁFICAS ---")
    print("1. Consultar datos")
    print("2. Salir")

def obtener_entrada():
    departamento = input("Departamento: ")
    municipio = input("Municipio: ")
    cultivo = input("Cultivo: ")
    try:
        n_registros = int(input("Número de registros a consultar: "))
    except ValueError:
        print("Error: Debe ingresar un número entero.")
        return None, None, None, None
    return departamento, municipio, cultivo, n_registros

def mostrar_resultados(datos_filtrados, medianas):
    print("\n--- RESULTADOS ---")
    columnas_a_mostrar = ['Departamento', 'Municipio', 'Cultivo', 'Topografia']
    columnas_existentes = [col for col in columnas_a_mostrar if col in datos_filtrados.columns]
    
    print(datos_filtrados[columnas_existentes])
    print("\n--- MEDIANAS DE VARIABLES EDÁFICAS ---")
    for variable, mediana in medianas.items():
        if pd.isna(mediana):
            print(f"{variable}: No disponible")
        else:
            print(f"{variable}: {mediana:.2f}")

