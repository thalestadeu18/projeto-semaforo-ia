import cv2
import mediapipe as mp
import serial
import time

# --- CONFIGURAÇÃO SERIAL ---
try:
    arduino = serial.Serial('COM4', 9600, timeout=1)
    time.sleep(2) 
    print("Conectado ao Arduino com sucesso!")
except:
    print("Erro: Não foi possível conectar ao Arduino. Verifique a porta COM.")
    exit()

# --- CONFIGURAÇÃO DA IA ---
mp_face_detection = mp.solutions.face_detection
face_detection = mp_face_detection.FaceDetection(model_selection=0, min_detection_confidence=0.78)
cap = cv2.VideoCapture(0)

# --- VARIÁVEIS DE CONTROLE DOS CICLOS ---
MODO_ATUAL = "CURTO" # Pode ser "CURTO" (15s) ou "LONGO" (60s)
SINAL_ABERTO = True  # True = Verde para carros, False = Vermelho (Arduino executando)

inicio_do_verde = time.time()
tempo_bloqueado_ate = 0
pedestre_detectado = False
ultimo_segundo_printado = -1
frames_com_rosto = 0
FRAMES_NECESSARIOS = 5 

print("🚦 [CICLO CURTO] Sinal Verde. Aguardando 15s de cooldown...")

while cap.isOpened():
    success, image = cap.read()
    if not success: break

    tempo_atual = time.time()

    # Se o Arduino estiver executando o ciclo físico, apenas mantém a câmera atualizando
    if not SINAL_ABERTO:
        if tempo_atual >= tempo_bloqueado_ate:
            SINAL_ABERTO = True
            inicio_do_verde = time.time() # Reseta o cronômetro para o novo ciclo verde
            ultimo_segundo_printado = -1
            pedestre_detectado = False
            print(f"\n🔄 Sinal Verde reiniciado! Modo Atual: {MODO_ATUAL}")
    else:
        # CONTAGEM DO TEMPO VERDE
        tempo_decorrido = int(tempo_atual - inicio_do_verde)

        # 1. DETECÇÃO DO PEDESTRE (Só importa se estivermos no Modo Curto)
        if results := face_detection.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB)):
            if results.detections:
                frames_com_rosto += 1
                if frames_com_rosto >= FRAMES_NECESSARIOS and not pedestre_detectado:
                    if MODO_ATUAL == "CURTO":
                        print("\n👤 Pedestre detectado! Aguardando fim do cooldown para fechar...")
                        pedestre_detectado = True
            else:
                frames_com_rosto = 0

        # 2. EXIBIÇÃO DO TEMPO NO TERMINAL (Sem spam)
        tempo_limite = 15 if MODO_ATUAL == "CURTO" else 60
        if tempo_decorrido != ultimo_segundo_printado and tempo_decorrido <= tempo_limite:
            print(f"🚗 Verde ({MODO_ATUAL}): {tempo_decorrido}s / {tempo_limite}s", end="\r")
            ultimo_segundo_printado = tempo_decorrido

        # 3. LÓGICA DE DECISÃO DOS CICLOS
        
        # MODO CURTO: Fecha assim que der 15s SE houver pedestre. Se não houver, espera dar 15s e fecha do mesmo jeito.
        if MODO_ATUAL == "CURTO":
            if tempo_decorrido >= 15:
                if pedestre_detectado:
                    print("\n🚨 [CICLO CURTO] Fechando por pedestre! (Espera: 10s)")
                    arduino.write(b'P') # Comando Pedestre (10s)
                    tempo_bloqueado_ate = tempo_atual + 3 + 10 # 3s amarelo + 10s pedestre
                else:
                    print("\n⏰ [CICLO CURTO] 15s atingidos sem pedestre. Fechando padrão! (Espera: 15s)")
                    arduino.write(b'N') # Comando Normal (15s)
                    tempo_bloqueado_ate = tempo_atual + 3 + 15 # 3s amarelo + 15s padrão
                
                SINAL_ABERTO = False
                MODO_ATUAL = "LONGO" # Próximo ciclo obrigatoriamente será o longo

        # MODO LONGO: Ignora pedestres e espera obrigatoriamente dar os 60 segundos
        elif MODO_ATUAL == "LONGO" and tempo_decorrido >= 60:
            print("\n⏰ [CICLO LONGO] 60s atingidos. Fechando padrão! (Espera: 15s)")
            arduino.write(b'N') # Comando Normal (15s)
            tempo_bloqueado_ate = tempo_atual + 3 + 15 # 3s amarelo + 15s padrão
            SINAL_ABERTO = False
            MODO_ATUAL = "CURTO" # Volta para o ciclo curto

    cv2.imshow('Detector de Pedestres', image)
    if cv2.waitKey(5) & 0xFF == 27: break 

cap.release()
cv2.destroyAllWindows()
arduino.close()