"""Detecta rostos em uma imagem com o classificador Haar Cascade do OpenCV.

Uso:
    python deteccao_imagem.py caminho/da/imagem.jpg
    python deteccao_imagem.py caminho/da/imagem.jpg --saida resultado.jpg
"""

import argparse
import sys

import cv2

CASCADE_ROSTO = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
COR_RETANGULO = (0, 0, 255)  # vermelho em BGR


def carregar_classificador() -> cv2.CascadeClassifier:
    classificador = cv2.CascadeClassifier(CASCADE_ROSTO)
    if classificador.empty():
        sys.exit("Não foi possível carregar o classificador Haar Cascade.")
    return classificador


def detectar_rostos(imagem, classificador):
    """Retorna uma lista de retângulos (x, y, largura, altura), um para cada rosto."""
    cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
    return classificador.detectMultiScale(
        cinza, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
    )


def desenhar_rostos(imagem, rostos) -> None:
    for (x, y, largura, altura) in rostos:
        cv2.rectangle(imagem, (x, y), (x + largura, y + altura), COR_RETANGULO, 2)


def main() -> None:
    parser = argparse.ArgumentParser(description="Detecta rostos em uma imagem.")
    parser.add_argument("imagem", help="caminho da imagem de entrada")
    parser.add_argument("--saida", help="salva a imagem com os rostos marcados neste caminho")
    args = parser.parse_args()

    imagem = cv2.imread(args.imagem)
    if imagem is None:
        sys.exit(f"Não foi possível abrir a imagem: {args.imagem}")

    rostos = detectar_rostos(imagem, carregar_classificador())
    print(f"{len(rostos)} rosto(s) encontrado(s).")
    desenhar_rostos(imagem, rostos)

    if args.saida:
        cv2.imwrite(args.saida, imagem)
        print(f"Resultado salvo em {args.saida}")
    else:
        cv2.imshow("Rostos encontrados (pressione qualquer tecla para sair)", imagem)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
