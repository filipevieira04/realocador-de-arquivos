from pathlib import Path
import shutil


TIPOS = {
# Documentos de texto
    ".txt": "Textos",
    ".doc": "Word",
    ".docx": "Word",
    ".odt": "Word",
    ".rtf": "Word",
    ".pdf": "PDF",

    # Planilhas
    ".xls": "Excel",
    ".xlsx": "Excel",
    ".xlsm": "Excel",
    ".ods": "Excel",
    ".csv": "Excel",

    # Apresentações
    ".ppt": "PowerPoint",
    ".pptx": "PowerPoint",
    ".odp": "PowerPoint",

    # Imagens
    ".jpg": "Fotos",
    ".jpeg": "Fotos",
    ".png": "Fotos",
    ".gif": "Fotos",
    ".bmp": "Fotos",
    ".svg": "Fotos",
    ".webp": "Fotos",
    ".tiff": "Fotos",
    ".ico": "Fotos",

    # Áudio
    ".mp3": "Audios",
    ".wav": "Audios",
    ".flac": "Audios",
    ".aac": "Audios",
    ".ogg": "Audios",
    ".m4a": "Audios",

    # Vídeo
    ".mp4": "Videos",
    ".avi": "Videos",
    ".mkv": "Videos",
    ".mov": "Videos",
    ".wmv": "Videos",
    ".flv": "Videos",
    ".webm": "Videos",

    # Compactados
    ".zip": "Compactados",
    ".rar": "Compactados",
    ".7z": "Compactados",
    ".tar": "Compactados",
    ".gz": "Compactados",

    # Executáveis e instaladores
    ".exe": "Executaveis",
    ".msi": "Executaveis",
    ".apk": "Executaveis",

    # Código / Desenvolvimento
    ".py": "Codigo",
    ".js": "Codigo",
    ".html": "Codigo",
    ".css": "Codigo",
    ".java": "Codigo",
    ".c": "Codigo",
    ".cpp": "Codigo",
    ".json": "Codigo",
    ".xml": "Codigo",
    ".sql": "Codigo",

    # Fontes
    ".ttf": "Fontes",
    ".otf": "Fontes",
}


def caminho(nome):
    while True:
        texto = input(f'Digite o caminho da pasta {nome}: ').strip().strip('"')
        pasta = Path(texto)
        if pasta.is_dir():
            return pasta.resolve()
        print("Digite o caminho de uma pasta existente!")


def nome_livre(destino):
    if not destino.exists():
        return destino
    contador = 1
    while True:
        candidato = destino.with_name(f"{destino.stem} ({contador}){destino.suffix}")
        if not candidato.exists():
            return candidato
        contador += 1


def movedor(item, pasta_final):
    extensao = item.suffix.lower()

    if extensao in TIPOS:
        nome_pasta = TIPOS[extensao]
    else:
        return False

    destino = pasta_final / nome_pasta
    destino.mkdir(exist_ok=True)
    shutil.move(item, nome_livre(destino / item.name))
    return True


