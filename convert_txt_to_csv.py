# Script de conversion household_power_consumption.txt en load.csv
import pandas as pd

def convert_txt_to_csv(txt_path, csv_path):
    chunk_size = 500_000
    chunks = []
    total_rows = 0
    for chunk in pd.read_csv(txt_path, sep=';', low_memory=False, na_values=['?'], chunksize=chunk_size):
        # Fusionner les colonnes Date et Time en un index datetime
        chunk['Datetime'] = pd.to_datetime(chunk['Date'] + ' ' + chunk['Time'], dayfirst=True, errors='coerce')
        chunk = chunk.drop(['Date', 'Time'], axis=1)
        chunk = chunk.set_index('Datetime')
        # Garder uniquement la colonne Global_active_power
        if 'Global_active_power' in chunk.columns:
            chunk = chunk[['Global_active_power']]
            chunk = chunk.rename(columns={'Global_active_power': 'load'})
        # Supprimer les lignes avec un index Datetime manquant
        chunk = chunk[chunk.index.notnull()]
        total_rows += len(chunk)
        chunks.append(chunk)
    df = pd.concat(chunks)
    print(f"Total lignes traitées : {total_rows}")
    # Sauvegarder en CSV avec séparateur point-virgule
    df.to_csv(csv_path, sep=';')

if __name__ == "__main__":
    convert_txt_to_csv('household_power_consumption.txt', 'load.csv')
