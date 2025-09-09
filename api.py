import pandas as pd

def cargar_datos(ruta_archivo):
    if ruta_archivo.endswith('.xlsx'):
        datos = pd.read_excel(ruta_archivo)
    elif ruta_archivo.endswith('.csv'):
        datos = pd.read_csv(ruta_archivo)
    else:
        raise ValueError("Formato de archivo no soportado. Use .xlsx o .csv")
    return datos

def filtrar_datos(datos, departamento, municipio, cultivo, n_registros):
    datos_filtrados = datos[
        (datos['Departamento'].astype(str).str.lower() == departamento.lower()) &
        (datos['Municipio'].astype(str).str.lower() == municipio.lower()) &
        (datos['Cultivo'].astype(str).str.lower() == cultivo.lower())
    ]
    return datos_filtrados.head(n_registros)

def calcular_mediana(datos_filtrados):
    medianas = {
        'pH': datos_filtrados['pH agua:suelo 2,5:1,0'].median(),
        
        'Materia orgánica (MO) %': datos_filtrados['Materia orgánica (MO) %'].median(),
        
        'Fósforo (P) Bray II mg/kg': datos_filtrados['Fósforo (P) Bray II mg/kg'].median(),
        
        'Azufre (S) Fosfato monocalcico mg/kg': datos_filtrados['Azufre (S) Fosfato monocalcico mg/kg'].median(),
        
        'Acidez (Al+H) KCL cmol(+)/kg': datos_filtrados['Acidez (Al+H) KCL cmol(+)/kg'].median(),
        
        'Aluminio (Al) intercambiable cmol(+)/kg': datos_filtrados['Aluminio (Al) intercambiable cmol(+)/kg'].median(),
        
        'Calcio (Ca) intercambiable cmol(+)/kg': datos_filtrados['Calcio (Ca) intercambiable cmol(+)/kg'].median(),
        
        'Magnesio (Mg) intercambiable cmol(+)/kg': datos_filtrados['Magnesio (Mg) intercambiable cmol(+)/kg'].median(),
        
        'Potasio (K) intercambiable cmol(+)/kg': datos_filtrados['Potasio (K) intercambiable cmol(+)/kg'].median(),
        
        'Sodio (Na) intercambiable cmol(+)/kg': datos_filtrados['Sodio (Na) intercambiable cmol(+)/kg'].median(),
        
        'Capacidad intercambio catiónico (CICE) cmol(+)/kg': datos_filtrados['capacidad de intercambio cationico (CICE) suma de bases cmol(+)/kg'].median(),
        
        'Conductividad eléctrica (CE) dS/m': datos_filtrados['Conductividad el‚ctrica (CE) relacion 2,5:1,0 dS/m'].median(),
        
        'Hierro (Fe) disponible Olsen mg/kg': datos_filtrados['Hierro (Fe) disponible olsen mg/kg'].median(),
        
        'Cobre (Cu) disponible mg/kg': datos_filtrados['Cobre (Cu) disponible mg/kg'].median(),
        
        'Manganeso (Mn) disponible Olsen mg/kg': datos_filtrados['Manganeso (Mn) disponible Olsen mg/kg'].median(),
        
        'Zinc (Zn) disponible Olsen mg/kg': datos_filtrados['Zinc (Zn) disponible Olsen mg/kg'].median(),
        
        'Boro (B) disponible mg/kg': datos_filtrados['Boro (B) disponible mg/kg'].median(),
        
        'Hierro (Fe) disponible doble ácido mg/kg': datos_filtrados['Hierro (Fe) disponible doble  cido mg/kg'].median(),
        
        'Cobre (Cu) disponible doble ácido mg/kg': datos_filtrados['Cobre (Cu) disponible doble acido mg/kg'].median(),
        
        'Manganeso (Mn) disponible doble ácido mg/kg': datos_filtrados['Manganeso (Mn) disponible doble acido mg/kg'].median(),
        
        'Zinc (Zn) disponible doble ácido mg/kg': datos_filtrados['Zinc (Zn) disponible doble  cido mg/kg'].median()
    }
    return medianas

def verificar_columnas(datos):
    print("Columnas disponibles en el dataset:")
    for columna in datos.columns:
        print(f"- {columna}")