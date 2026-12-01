# 👤 Detecção Facial com OpenCV

Scripts em Python que encontram rostos **em imagens** e **em tempo real pela webcam**, usando o classificador Haar Cascade do OpenCV. Cada rosto encontrado é marcado com um retângulo, e o programa informa quantos rostos detectou.

## ✨ Funcionalidades

* **Detecção em imagens:** recebe o caminho de uma foto, mostra o resultado em uma janela ou salva a imagem marcada em um arquivo (`--saida`).
* **Detecção pela webcam:** marca os rostos quadro a quadro e mostra a contagem na tela. Aceita escolher a câmera (`--camera`).
* **Mensagens de erro claras** quando a imagem não existe, a câmera não abre ou o classificador não carrega.
* Funções reaproveitáveis (`detectar_rostos`, `desenhar_rostos`) compartilhadas entre os dois scripts.

## 🧠 Como funciona

1. A imagem (ou o quadro da câmera) é convertida para tons de cinza, o formato que o classificador usa.
2. O classificador **Haar Cascade** (`haarcascade_frontalface_default.xml`, que já vem com o OpenCV) percorre a imagem em várias escalas procurando padrões de um rosto de frente.
3. Para cada rosto encontrado, o OpenCV devolve a posição e o tamanho, e o programa desenha um retângulo nesse lugar.

Os parâmetros `scaleFactor=1.1`, `minNeighbors=5` e `minSize=(30, 30)` equilibram precisão e falsos positivos.

## 🛠️ Tecnologias

* Python 3.9 ou mais novo
* [OpenCV](https://opencv.org) 4 (`opencv-python`)

## 📂 Estrutura

```text
├── deteccao_imagem.py   # detecção em uma imagem (e funções compartilhadas)
├── deteccao_webcam.py   # detecção em tempo real pela webcam
└── requirements.txt     # dependências
```

## ▶️ Como rodar

```bash
git clone https://github.com/inglid-sandeski/deteccao-facial-opencv.git
cd deteccao-facial-opencv

python -m venv .venv
# Windows: .venv\Scripts\activate   |   Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

**Em uma imagem:**

```bash
python deteccao_imagem.py minha_foto.jpg                     # abre uma janela com o resultado
python deteccao_imagem.py minha_foto.jpg --saida resultado.jpg  # salva a imagem marcada
```

**Pela webcam** (pressione `q` para sair):

```bash
python deteccao_webcam.py
python deteccao_webcam.py --camera 1   # outra câmera
```

## 🔭 Limitações e próximos passos

* O Haar Cascade detecta bem rostos **de frente** e com boa iluminação, mas falha com rostos de perfil, inclinados ou parcialmente cobertos.
* Um próximo passo é comparar com detectores baseados em redes neurais (como o módulo DNN do OpenCV ou o MediaPipe), que são mais precisos.
* Detectar também olhos e sorrisos com os outros classificadores do OpenCV.

## 👩‍💻 Autora

**Inglid Sandeski**, estudante de Sistemas de Informação na UNEMAT.
[Portfólio](https://inglid-sandeski.github.io) · [LinkedIn](https://www.linkedin.com/in/inglid-sandeski-1077861ba/) · [GitHub](https://github.com/inglid-sandeski)
