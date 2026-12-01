"""Detecta rostos em tempo real pela webcam com o classificador Haar Cascade do OpenCV.

Uso:
    python deteccao_webcam.py            # usa a câmera padrão (0)
    python deteccao_webcam.py --camera 1 # usa outra câmera

Pressione "q" para sair.
"""

import argparse
import sys

import cv2

from deteccao_imagem import carregar_classificador, desenhar_rostos, detectar_rostos


def main() -> None:
    parser = argparse.ArgumentParser(description="Detecta rostos pela webcam.")
    parser.add_argument("--camera", type=int, default=0, help="índice da câmera (padrão: 0)")
    args = parser.parse_args()

    video = cv2.VideoCapture(args.camera)
    if not video.isOpened():
        sys.exit(f"Não foi possível acessar a câmera {args.camera}.")

    classificador = carregar_classificador()
    try:
        while True:
            conectado, frame = video.read()
            if not conectado:
                print("A câmera parou de enviar imagens.")
                break

            rostos = detectar_rostos(frame, classificador)
            desenhar_rostos(frame, rostos)
            cv2.putText(frame, f"Rostos: {len(rostos)}", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
            cv2.imshow("Detecção facial (q para sair)", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        video.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
