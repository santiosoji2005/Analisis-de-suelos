# Consulta de Propiedades Edáficas

Este proyecto en Python permite consultar y analizar **propiedades edáficas (suelos)** a partir de archivos de resultados de laboratorio en formato **Excel (.xlsx)** o **CSV (.csv)**.  

El programa filtra los datos por **departamento, municipio y cultivo**, y muestra tanto los registros seleccionados como las **medianas de diferentes variables edáficas** (pH, materia orgánica, nutrientes, entre otros).

---

## 🚀 Estructura del proyecto

- **main.py** → Archivo principal que coordina la ejecución del programa.  
- **api.py** → Contiene las funciones para cargar datos, filtrar información, calcular medianas y verificar columnas.  
- **ui.py** → Se encarga de la interacción con el usuario (menú, entradas y visualización de resultados).  
- **resultado_laboratorio_suelo.xlsx** → Archivo de datos de ejemplo (puede reemplazarse por otro en formato `.xlsx` o `.csv`).  

---

## ⚙️ Requisitos

- Python 3.8 o superior  
- Librería **pandas**  

Puedes instalar pandas ejecutando:  

```bash
pip install pandas

## EJEMPLO DE USO

--- CONSULTA DE PROPIEDADES EDÁFICAS ---
1. Consultar datos
2. Salir

Seleccione una opción: 1
Departamento: Antioquia
Municipio: Medellín
Cultivo: Café
Número de registros a consultar: 5
