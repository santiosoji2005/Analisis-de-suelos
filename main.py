import api
import ui

def main():
    ruta_archivo = "resultado_laboratorio_suelo.xlsx"
    datos = api.cargar_datos(ruta_archivo)
    
    while True:
        ui.mostrar_menu()
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            departamento, municipio, cultivo, n_registros = ui.obtener_entrada()
            if departamento is None:
                continue
            
            datos_filtrados = api.filtrar_datos(datos, departamento, municipio, cultivo, n_registros)
            
            if datos_filtrados.empty:
                print("No se encontraron registros con esos criterios.")
            else:
                medianas = api.calcular_mediana(datos_filtrados)
                ui.mostrar_resultados(datos_filtrados, medianas)
                
        elif opcion == '2':
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    main()