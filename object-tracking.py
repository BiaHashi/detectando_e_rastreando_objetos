# Importa o OpenCV, que permite trabalhar com imagens e vídeos.
# Neste código, será utilizado para rastrear objetos em um vídeo.
import cv2

# Importa o módulo time, que permite trabalhar com tempo
# e criar pausas durante a execução do programa.
import time

# Importa o módulo math, que disponibiliza funções matemáticas.
# Neste código, será utilizado para calcular a raiz quadrada.
import math


# Define as coordenadas do ponto de referência da cesta.
# p1 = posição horizontal (eixo X).
# p2 = posição vertical (eixo Y).
p1 = 530
p2 = 300


# Cria duas listas vazias para armazenar a trajetória do objeto.
# xs = guarda as coordenadas horizontais.
# ys = guarda as coordenadas verticais.
xs = []
ys = []


# Abre o arquivo de vídeo chamado bb3.mp4.
# A variável video armazena o objeto responsável pela leitura do vídeo.
video = cv2.VideoCapture("bb3.mp4")


# Cria um rastreador de objetos utilizando o algoritmo CSRT.
# Tracker significa "rastreador".
# Esse algoritmo acompanha a posição de um objeto
# ao longo dos frames do vídeo.
tracker = cv2.TrackerCSRT_create()


# Lê o primeiro frame do vídeo.
# returned = indica se a leitura funcionou (True ou False).
# img = armazena a imagem capturada.
returned,img = video.read()


# Permite selecionar manualmente o objeto que será rastreado.
# ROI significa "Region of Interest" (Região de Interesse).
# "raastreando" = nome da janela de seleção.
# img = imagem na qual será realizada a seleção.
# False = não exibe as linhas de mira durante a seleção.
# bbox = guarda as coordenadas e dimensões da região selecionada.
# bbox significa "Bounding Box" (caixa delimitadora).
bbox = cv2.selectROI("raastreando",img,False)


# Inicializa o rastreador utilizando a primeira imagem
# e a região do objeto selecionado.
# init() significa "inicializar".
tracker.init(img,bbox)


# Mostra no terminal as coordenadas e dimensões
# da região selecionada.
print(bbox)


# Cria uma função para desenhar um retângulo
# ao redor do objeto rastreado.
# img = imagem na qual o retângulo será desenhado.
# bbox = coordenadas e dimensões do objeto rastreado.
def draw_box(img,bbox):

    # Obtém os quatro valores armazenados em bbox.
    # int() converte os valores para números inteiros.
    # x = posição horizontal do canto superior esquerdo.
    # y = posição vertical do canto superior esquerdo.
    # w = width (largura do objeto).
    # h = height (altura do objeto).
    x,y,w,h = int(bbox[0]),int(bbox[1]),int(bbox[2]),int(bbox[3])

    # Desenha um retângulo ao redor do objeto rastreado.
    # img = imagem na qual será desenhado.
    # (x,y) = coordenadas do canto superior esquerdo.
    # (x+w,y+h) = coordenadas do canto inferior direito.
    # (255,0,255) = cor magenta no formato BGR.
    # 3 = espessura das linhas em pixels.
    # 1 = parâmetro que define o tipo de linha.
    cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,255),3,1)

    # Escreve o texto "rastreando" sobre a imagem.
    # (75,90) = posição inicial do texto.
    # FONT_HERSHEY_SIMPLEX = estilo da fonte.
    # 0.7 = escala do tamanho da fonte.
    # (0,255,0) = cor verde no formato BGR.
    # 2 = espessura das letras.
    cv2.putText(img,"rastreando",(75,90),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,255,0),2)

    # Obtém novamente as coordenadas e dimensões do objeto.
    # Essa linha repete uma operação já realizada anteriormente.
    x,y,w,h = int(bbox[0]),int(bbox[1]),int(bbox[2]),int(bbox[3])


# Cria uma função para acompanhar a trajetória do objeto
# e verificar sua proximidade com o ponto de referência da cesta.
# Goal significa "alvo" ou "objetivo".
# Track significa "rastrear" ou "acompanhar".
def goal_track(img,bbox):

    # Obtém as coordenadas e dimensões do objeto rastreado.
    x,y,w,h = int(bbox[0]),int(bbox[1]),int(bbox[2]),int(bbox[3])

    # Calcula a coordenada horizontal do centro do objeto.
    # Divide a largura por 2 e soma à posição horizontal inicial.
    c1 = x+int(w/2)

    # Calcula a coordenada vertical do centro do objeto.
    # Divide a altura por 2 e soma à posição vertical inicial.
    c2 = y+int(h/2)


    # Desenha um círculo verde no centro do objeto rastreado.
    # (c1,c2) = coordenadas do centro do círculo.
    # 2 = raio do círculo em pixels.
    # (0,255,0) = cor verde no formato BGR.
    # 5 = espessura do círculo.
    cv2.circle(img,(c1,c2),2,(0,255,0),5)

    # Desenha um círculo verde no ponto de referência da cesta.
    # (p1,p2) = coordenadas fixas da cesta.
    # 2 = raio do círculo.
    # 3 = espessura do círculo.
    cv2.circle(img,(int(p1),int(p2)),2,(0,255,0),3)


    # Calcula a distância entre o centro do objeto e a cesta.
    # c1-p1 = diferença entre as posições horizontais.
    # c2-p2 = diferença entre as posições verticais.
    # **2 = eleva um número ao quadrado.
    # math.sqrt() = calcula a raiz quadrada.
    # O resultado representa a distância em pixels.
    dist = math.sqrt(((c1-p1)**2)+((c2-p2)**2))

    # Mostra no terminal a distância calculada.
    print(dist)


    # Verifica se a distância entre o objeto e a cesta
    # é menor ou igual a 20 pixels.
    if dist <= 20:

        # Escreve o texto "Cesta" sobre a imagem.
        # O programa considera que o objeto atingiu a cesta
        # quando entra nessa região de proximidade.
        cv2.putText(img,"Cesta",(300,90),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,255,0),2)


    # Adiciona a posição horizontal atual do objeto à lista xs.
    # append() significa "acrescentar".
    xs.append(c1)

    # Adiciona a posição vertical atual do objeto à lista ys.
    ys.append(c2)


    # Percorre os índices das coordenadas armazenadas.
    # len(xs) = quantidade de posições horizontais armazenadas.
    # range() gera uma sequência de números inteiros.
    # O último ponto armazenado não será percorrido.
    for i in range(len(xs)-1):

        # Desenha um círculo vermelho em cada posição anterior.
        # xs[i] = posição horizontal armazenada no índice i.
        # ys[i] = posição vertical armazenada no índice i.
        # 2 = raio do círculo.
        # (0,0,255) = cor vermelha no formato BGR.
        # 5 = espessura do círculo.
        # Esses círculos representam a trajetória do objeto.
        cv2.circle(img,(xs[i],ys[i]),2,(0,0,255),5)


# Repete o programa continuamente até mandarmos parar.
while True:

    # Lê o próximo frame do vídeo.
    # check = indica se a leitura funcionou.
    # img = armazena a imagem capturada.
    check,img = video.read()


    # Atualiza o rastreador utilizando o novo frame.
    # update() significa "atualizar".
    # success = indica se o objeto foi localizado.
    # bbox = novas coordenadas e dimensões do objeto rastreado.
    success,bbox = tracker.update(img)


    # Verifica se o rastreador conseguiu localizar o objeto.
    if success:

        # Chama a função responsável por desenhar
        # o retângulo ao redor do objeto rastreado.
        draw_box(img,bbox)


    # Executa este bloco caso o rastreamento tenha falhado.
    else:

        # Escreve o texto "errou" na cor vermelha.
        # Indica que o rastreador não conseguiu localizar o objeto.
        cv2.putText(img,"errou",(75,90),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,0,255),2)


    # Chama a função responsável por calcular a distância
    # até a cesta e desenhar a trajetória do objeto.
    goal_track(img,bbox)


    # Exibe a imagem modificada em uma janela chamada "Resultado".
    cv2.imshow("Resultado",img)


    # Aguarda aproximadamente 25 milissegundos
    # e verifica se alguma tecla foi pressionada.
    # Guarda o código da tecla na variável key.
    key = cv2.waitKey(25)


    # Verifica se a tecla Espaço foi pressionada.
    # 32 = código correspondente à tecla Espaço.
    if key == 32:

        # Informa no terminal que o programa foi interrompido.
        print("Interrompido")

        # Encerra o laço de repetição.
        break


# Encerra a leitura e libera o arquivo de vídeo.
video.release()

# Fecha todas as janelas abertas pelo OpenCV.
cv2.destroyAllWindows()