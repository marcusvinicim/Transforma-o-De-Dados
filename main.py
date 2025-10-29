import pdfplumber
import pandas as pd
import zipfile

headers = ["PROCEDIMENTO", "RN (alteração)", "VIGÊNCIA", "OD", "AMB", "HCO", "HSO", "REF", "PAC", "DUT", "SUBGRUPO",
           "GRUPO", "CAPÍTULO"]

# Inicializar uma lista para armazenar tabelas
all_tables = []

# Abrir o PDF e extrair tabelas
with pdfplumber.open("anexo.pdf") as pdf:
    for i, page in enumerate(pdf.pages):
        # Extrair tabelas
        tables = page.extract_tables()
        if tables:
            for table in tables:
                all_tables.append(table)

# Criar o DataFrame
if all_tables:
    df = pd.concat([pd.DataFrame(table) for table in all_tables], ignore_index=True)  # Concatenar todas as tabelas
    df.columns = headers[:len(df.columns)]  # Substituir os cabeçalhos padrão pelos personalizados

    # Remover duplicações no conteúdo
    df = df.drop_duplicates()
    df = df.replace({"OD": "Seg. Odontológica", "AMB": "Seg. Ambulatorial"})

    # Salvar em CSV
    df.to_csv("testeDados.csv", index=False)
    print("Arquivo CSV gerado: 'testeDados.csv'")
else:
    print("Nenhuma tabela encontrada no PDF.")


def converterzip(csvfile, zip_files):
    # Criar um arquivo ZIP e adicionar o arquivo CSV a ele
    with zipfile.ZipFile(zip_files, "w") as zipf:
        zipf.write(csv_file, arcname=csvfile)
    print(f"Arquivo '{csv_file}' foi compactado como '{zip_files}'!")


nome = "USUARIO"

# Exemplo de uso
csv_file = "testeDados.csv"  # Nome do arquivo CSV existente
zip_file = f"Teste_{nome}.zip"  # Nome do arquivo ZIP desejado
converterzip(csv_file, zip_file)
