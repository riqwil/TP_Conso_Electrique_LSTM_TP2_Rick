# Script pour extraire les lignes à partir de la 1 048 577ème du fichier household_power_consumption.txt

def extract_from_line(input_path, output_path, start_line=1048577):
    with open(input_path, 'r', encoding='utf-8') as fin:
        with open(output_path, 'w', encoding='utf-8') as fout:
            for i, line in enumerate(fin, 1):
                if i >= start_line:
                    fout.write(line)

if __name__ == "__main__":
    extract_from_line('household_power_consumption.txt', 'household_power_consumption_part2.txt', 1048577)
