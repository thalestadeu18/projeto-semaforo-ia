# Semáforo Inteligente com Visão Computacional e Arduino

Projeto acadêmico que integra **Python, OpenCV, comunicação serial e Arduino** para simular um sistema de controle semafórico baseado na detecção de presença diante da câmera.

## Sobre o projeto

O sistema utiliza uma webcam para realizar detecção por visão computacional e uma **máquina de estados** para controlar os ciclos do semáforo. Quando uma presença é detectada dentro das regras definidas, o Python envia comandos pela porta serial para o Arduino, que controla os LEDs do semáforo.

O projeto foi desenvolvido em etapas: pesquisa de modelos de visão computacional, testes isolados de reconhecimento, definição das regras de decisão e integração com o código do Arduino.

## Meu papel no projeto

- Pesquisa e avaliação da abordagem de visão computacional utilizada
- Implementação e testes da detecção com OpenCV
- Definição das regras de decisão do sistema
- Estruturação da lógica como máquina de estados
- Integração entre Python e Arduino por comunicação serial
- Testes e integração final do sistema

## Lógica de funcionamento

### Ciclo curto

- O semáforo permanece aberto por pelo menos 15 segundos.
- Após o período mínimo, uma presença detectada pode acionar a travessia.
- A via é fechada para permitir a travessia e, depois, o sistema passa para o ciclo longo.
- Se nenhuma presença for detectada, o ciclo pode permanecer aberto até o limite de 60 segundos.

### Ciclo longo

- É utilizado após uma travessia acionada durante o ciclo curto.
- O semáforo permanece aberto por até 60 segundos para compensar o fluxo de veículos.
- Ao final, retorna ao ciclo curto.

A implementação atual utiliza variáveis de estado e controle de tempo para coordenar essas transições.

## Tecnologias

- **Python 3.13+**
- **OpenCV** — detecção baseada em Haar Cascade
- **PySerial** — comunicação serial
- **C++ / Arduino IDE**
- **Arduino Uno/Mega**
- Webcam

> Observação: a implementação atual utiliza `haarcascade_frontalface_default.xml`. Portanto, a detecção realizada pelo código é baseada em **rostos**, e não em um modelo especializado de detecção de pedestres. O termo “presença” é utilizado no README para descrever o comportamento sem atribuir ao projeto uma capacidade que o código atual não implementa.

## Hardware

| Componente | Pino Arduino |
|---|---:|
| LED vermelho — carros | 13 |
| LED amarelo — carros | 12 |
| LED verde — carros | 11 |
| LED vermelho — pedestres | 10 |
| LED verde — pedestres | 9 |

Utilize resistores adequados para os LEDs.

## Como executar

### 1. Arduino

1. Abra `semaforo.ino` na Arduino IDE.
2. Selecione a placa e a porta serial corretas.
3. Faça o upload do código.
4. Feche a Arduino IDE para liberar a porta serial para o Python.

### 2. Python

Instale as dependências:

```bash
pip install opencv-python pyserial
```

No código, ajuste a porta serial caso `COM4` não corresponda ao Arduino conectado.

Execute:

```bash
python main.py
```

Pressione **ESC** para encerrar a execução.

## Arquivos principais

- `main.py` — detecção, máquina de estados e comunicação serial
- `semaforo.ino` — controle dos LEDs no Arduino
- `haarcascade_frontalface_default.xml` — classificador Haar utilizado pelo OpenCV

## Objetivo

Projeto desenvolvido durante a formação em Análise e Desenvolvimento de Sistemas para praticar **Python, visão computacional, lógica de sistemas, comunicação entre software e hardware e integração de componentes**.
