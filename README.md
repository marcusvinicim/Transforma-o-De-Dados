# Teste De Transformação De Dados

Este projeto automatiza a extração, tratamento e compactação de dados do Rol de Procedimentos e Eventos em Saúde, documento oficial da ANS (Agência Nacional de Saúde Suplementar). O script lê um arquivo PDF contendo as tabelas do rol, extrai todas as informações relevantes utilizando a biblioteca pdfplumber, organiza os dados em um DataFrame do pandas, remove duplicações, ajusta os cabeçalhos e realiza substituições padronizadas (como siglas de segmentações assistenciais). Em seguida, os dados são exportados para um arquivo CSV e compactados automaticamente em formato ZIP, facilitando o armazenamento, o compartilhamento e a análise das informações de cobertura e vigência dos procedimentos médicos, hospitalares e odontológicos do sistema de saúde suplementar.
## Funcionalidades
- Extrai tabelas de um PDF usando `pdfplumber`.
- Processa dados (remoção de duplicatas, ajuste de cabeçalhos e substituição de valores).
- Salva os dados em um arquivo CSV e compacta em ZIP.

## Requisitos
As bibliotecas necessárias estão listadas no `requirements.txt`. Instale com o comando:
```bash
pip install -r requirements.txt


