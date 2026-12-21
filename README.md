# Organizador de Arquivos

Este repositório contém um organizador de arquivos para terminal, que pega os arquivos de uma pasta e os move para outra, separando-os em subpastas de acordo com o tipo.

## Como rodar o projeto

1. Instale o [Python](https://www.python.org/downloads/) 3.9 ou superior.
2. Abra o terminal na pasta do projeto (onde estão os arquivos `main.py` e `functions.py`).
3. O programa não precisa de nenhuma dependência externa, então não é necessário instalar nada além do Python.
4. Execute o programa:

No Windows:

```bash
python main.py
```

No Linux ou macOS, se necessário, use `python3`:

```bash
python3 main.py
```

## Como usar

1. Ao abrir o programa, digite o caminho da **pasta inicial**, ou seja, a pasta onde estão os arquivos que você quer organizar.
2. Digite o caminho da **pasta final**, ou seja, a pasta onde os arquivos organizados serão colocados.
3. Aguarde. Ao terminar, o programa mostra quantos arquivos foram movidos e quantos foram ignorados.

Exemplo de caminho:

```text
C:\Users\Seu Nome\Downloads
```

**Atenção:** os arquivos são **movidos**, e não copiados. Eles saem da pasta inicial e passam a existir apenas na pasta final. Faça um teste com uma pasta de exemplo antes de usar com arquivos importantes.

## Como funciona o programa

* O programa percorre a pasta inicial e **todas as suas subpastas**;

* Cada arquivo é movido para uma subpasta da pasta final, de acordo com a extensão:

| Subpasta | Extensões |
|---|---|
| Textos | `.txt` |
| Word | `.doc` `.docx` `.odt` `.rtf` |
| PDF | `.pdf` |
| Excel | `.xls` `.xlsx` `.xlsm` `.ods` `.csv` |
| PowerPoint | `.ppt` `.pptx` `.odp` |
| Fotos | `.jpg` `.jpeg` `.png` `.gif` `.bmp` `.svg` `.webp` `.tiff` `.ico` |
| Audios | `.mp3` `.wav` `.flac` `.aac` `.ogg` `.m4a` |
| Videos | `.mp4` `.avi` `.mkv` `.mov` `.wmv` `.flv` `.webm` |
| Compactados | `.zip` `.rar` `.7z` `.tar` `.gz` |
| Executaveis | `.exe` `.msi` `.apk` |
| Codigo | `.py` `.js` `.html` `.css` `.java` `.c` `.cpp` `.json` `.xml` `.sql` |
| Fontes | `.ttf` `.otf` |

* As subpastas são criadas automaticamente na pasta final, caso ainda não existam;

* Arquivos com extensão que não está na lista são **ignorados** e continuam no lugar original;

* Se já existir um arquivo com o mesmo nome no destino, o arquivo movido recebe um número no final, como `relatorio (1).pdf`, para que nada seja sobrescrito;

* A pasta inicial e a pasta final não podem ser a mesma;

* Arquivos que já estão dentro da pasta final são pulados;

* O programa só aceita caminhos de pastas que existem. Caso contrário, pede o caminho novamente.

## Estrutura do projeto

* `main.py`: pede as pastas ao usuário, percorre os arquivos e mostra o resultado final;

* `functions.py`: contém a lista de extensões, a validação do caminho, a criação de nomes livres e a função que move cada arquivo.
