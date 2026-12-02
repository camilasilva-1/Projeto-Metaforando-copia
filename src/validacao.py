
from PIL import Image, UnidentifiedImageError

FORMATOS_PERMITIDOS = {"png", "jpg", "jpeg", "webp", "bmp"}
TAMANHO_MAXIMO = 5 * 1024 * 1024
RESOLUCAO_MAXIMA = 20_000_000


def validar_formato(nome_arquivo):
    if "." not in nome_arquivo:
        return False

    extensao = nome_arquivo.rsplit(".", 1)[1].lower()

    return extensao in FORMATOS_PERMITIDOS


def validar_conteudo(arquivo):
    if arquivo is None:
        return False

    conteudo = arquivo.read()

    arquivo.seek(0)

    return len(conteudo) > 0


def validar_tamanho(arquivo):
    if arquivo is None:
        return False

    arquivo.seek(0, 2)

    tamanho = arquivo.tell()

    arquivo.seek(0)

    return 0 < tamanho <= TAMANHO_MAXIMO


def validar_resolucao(arquivo):
    if arquivo is None:
        return False

    try:
        arquivo.seek(0)

        with Image.open(arquivo) as imagem:
            largura, altura = imagem.size

        arquivo.seek(0)

        return largura * altura <= RESOLUCAO_MAXIMA

    except (UnidentifiedImageError, OSError, ValueError):
        arquivo.seek(0)
        return False


def validar_integridade_imagem(arquivo):
    if arquivo is None:
        return False

    try:
        arquivo.seek(0)

        with Image.open(arquivo) as imagem:
            imagem.verify()

        arquivo.seek(0)
        return True

    except (UnidentifiedImageError, OSError, ValueError):
        arquivo.seek(0)
        return False

def validar_arquivo_completo(nome_arquivo, arquivo):
    if not validar_formato(nome_arquivo):
        raise ValueError("Formato de arquivo não permitido.")

    if not validar_conteudo(arquivo):
        raise ValueError("Arquivo vazio.")

    if not validar_tamanho(arquivo):
        raise ValueError("Tamanho de arquivo inválido.")

    if not validar_resolucao(arquivo):
        raise ValueError("Resolução da imagem inválida.")

    if not validar_integridade_imagem(arquivo):
        raise ValueError("Imagem corrompida.")

    return True
