# 🚦 Semáforo Inteligente com Visão Computacional (MediaPipe + Arduino)

Este projeto implementa um sistema de semáforo inteligente urbano baseado em engenharia de tráfego dinâmica. Utilizando visão computacional (Inteligência Artificial) para monitorar a presença de pedestres na calçada através de uma webcam, o sistema alterna o tempo de abertura e fechamento das vias de forma eficiente, otimizando o fluxo de veículos e garantindo a segurança na travessia.

---

## 🧠 Lógica de Funcionamento (Máquina de Estados)

O sistema opera alternando entre dois ciclos principais de tráfego para evitar que o fluxo de veículos seja interrompido de forma caótica:

* **Ciclo Curto (15 segundos):** O semáforo dos carros abre e garante um *cooldown* obrigatório de 15 segundos para o trânsito fluir. 
    * Se a IA detectar um pedestre durante esse tempo, o sinal aguarda o fim dos 15 segundos e fecha **imediatamente por 10 segundos** para a travessia.
    * Se nenhum pedestre for detectado, ao fim dos 15 segundos o sinal fecha no modo padrão por **15 segundos**.
* **Ciclo Longo (60 segundos):** Após qualquer fechamento, o sistema entra no ciclo longo. Ele mantém o sinal verde para os carros por **60 segundos obrigatórios**, ignorando solicitações temporárias para dar vazão à avenida. Ao fim do tempo, fecha no modo padrão por **15 segundos** e retorna ao Ciclo Curto.

---

## 🛠️ Tecnologias Utilizadas

* **Linguagens:** Python 3.11 & C++ (Arduino IDE)
* **Visão Computacional:** OpenCV & MediaPipe (Detecção Facial com filtros anti-ruído de frame e confiança)
* **Comunicação:** PySerial (Protocolo de comunicação serial a 9600 bps)
* **Hardware:** Arduino Uno/Mega, 3 LEDs para o semáforo dos carros (Verde, Amarelo, Vermelho) e 2 LEDs para o semáforo dos pedestres (Verde, Vermelho).

---

## 🔌 Esquema de Ligação do Hardware

Conecte os LEDs nos pinos digitais do Arduino utilizando resistores adequados (ex: 220Ω):

| Componente | Pino Digital Arduino |
| :--- | :--- |
| 🔴 LED Vermelho (Carro) | `Pin 13` |
| 🟡 LED Amarelo (Carro) | `Pin 12` |
| 🟢 LED Verde (Carro) | `Pin 11` |
| 🔴 LED Vermelho (Pedestre) | `Pin 10` |
| 🟢 LED Verde (Pedestre) | `Pin 9` |

---

## 🚀 Como Executar o Projeto

### 1. Configuração do Arduino
1. Abra o arquivo `.ino` localizado na pasta do projeto utilizando a **Arduino IDE**.
2. Certifique-se de selecionar a placa correta e a porta correspondente (ex: `COM4`).
3. Faça o **Upload** do código para a placa.
4. **Importante:** Feche a Arduino IDE após o upload para liberar a porta serial para o Python.

### 2. Configuração do Ambiente Python
Certifique-se de estar com o ambiente virtual (`venv`) ativo no seu terminal e instale as dependências necessárias:

```bash
# Ativar ambiente virtual (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# Atualizar o gerenciador de pacotes e instalar dependências
pip install opencv-contrib-python
pip install mediapipe==0.10.5 --no-cache-dir
pip install pyserial
