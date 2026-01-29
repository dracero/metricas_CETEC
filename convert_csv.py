import os
import pandas as pd
from datetime import datetime

def convert_csv_to_excel():
    # Get current date in dd/mm/yyyy format
    current_date = datetime.now().strftime("%d/%m/%Y")
    
    # Get current directory
    current_dir = os.getcwd()
    
    # List all files in the directory
    files = os.listdir(current_dir)
    
    print(f"Buscando archivos .csv en: {current_dir}")
    
    csv_files = [f for f in files if f.endswith('.csv')]
    
    if not csv_files:
        print("No se encontraron archivos .csv.")
        return

    for filename in csv_files:
        try:
            print(f"Procesando: {filename}")
            
            # Read CSV file
            # Assuming standard CSV format, adjust delimiter if necessary (e.g., sep=';')
            # Trying to detect separator or default to comma. 
            # Often CSVs in Spanish regions might use semicolon. Let's start with default pandas behavior (comma)
            # but maybe we should peek at the file or assume comma first.
            # Given the filenames end in 'separated', maybe they are comma separated.
            df = pd.read_csv(filename)
            
            # Insert key column "Fecha" at position 0
            df.insert(0, "Fecha", current_date)
            
            # Define output filename
            output_filename = filename.replace('.csv', '.xlsx')
            
            # Save as Excel
            df.to_excel(output_filename, index=False)
            
            print(f"Creado: {output_filename}")
            
        except Exception as e:
            print(f"Error procesando {filename}: {e}")

if __name__ == "__main__":
    convert_csv_to_excel()
