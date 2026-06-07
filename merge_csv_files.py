# Script pour fusionner deux fichiers CSV avec la même entête, en gardant une seule entête

def merge_csv_files(file1, file2, output_file):
    with open(file1, 'r', encoding='utf-8') as f1, open(file2, 'r', encoding='utf-8') as f2, open(output_file, 'w', encoding='utf-8') as fout:
        # Écrire l'entête du premier fichier
        header = f1.readline()
        fout.write(header)
        # Écrire le contenu du premier fichier (hors entête)
        for line in f1:
            fout.write(line)
        # Sauter l'entête du second fichier
        f2.readline()
        # Écrire le contenu du second fichier
        for line in f2:
            fout.write(line)

if __name__ == "__main__":
    merge_csv_files('load1.csv', 'load2.csv', 'load.csv')
