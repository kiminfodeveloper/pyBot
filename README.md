# Human-Like Shorts Auto-Clicker 🤖

Este é um bot de automação de cliques para vídeos curtos (YouTube Shorts, TikTok, etc.) desenvolvido em Python. O diferencial deste projeto é a utilização de **logaritmos de movimento humano**, que simulam o comportamento real de um usuário para evitar detecções de bots.

## ✨ Funcionalidades

-   **Movimento Humano Simulado:** Utiliza interpolação com curvas *ease-in-out* e micro-tremores aleatórios.
-   **Configuração Interativa:** Defina as coordenadas dos botões diretamente pela interface do terminal.
-   **Modo de Descoberta:** Ferramenta inclusa para identificar posições X/Y na tela em tempo real.
-   **Segurança Avançada:**
    -   Suporte a `FailSafe` (mova o mouse para o canto superior esquerdo para parar).
    -   Pausas interruptíveis e randômicas.
    -   Detecção de erros consecutivos para evitar cliques infinitos em janelas erradas.

## 🚀 Tecnologias Utilizadas

-   [Python 3.x](https://www.python.org/)
-   [PyAutoGUI](https://pyautogui.readthedocs.io/) - Controle de mouse e teclado.
-   [Keyboard](https://github.com/boppreh/keyboard) - (Opcional) Para detecção de teclas de atalho globais.

## 📋 Pré-requisitos

Antes de começar, você precisará ter o Python instalado. Depois, instale as dependências necessárias:

```bash
pip install pyautogui keyboard
```

*Nota: A biblioteca `keyboard` pode exigir privilégios de administrador em alguns sistemas (como Linux).*

## 🛠️ Como Usar

1.  **Inicie o script:**
    ```bash
    python bot.py
    ```
2.  **Identifique as coordenadas:**
    -   Use a opção `3` para ver onde o mouse está na tela.
    -   Anote as posições dos botões de "Like" e "Next/Próximo".
3.  **Configure o Bot:**
    -   Use a opção `2` para definir os pontos de clique de forma interativa.
    -   Use a opção `4` para ajustar o tempo de espera entre os ciclos.
4.  **Execute:**
    -   Escolha a opção `1` e o bot iniciará a contagem regressiva.

## ⚠️ Aviso Legal

Este projeto foi criado para **fins educacionais e de estudo de automação**.
-   O uso de automação em plataformas de terceiros pode violar os Termos de Serviço delas.
-   Não me responsabilizo por suspensões de conta ou qualquer consequência do uso deste bot.
-   Use com moderação e responsabilidade.

---
Desenvolvido com ❤️ por [Seu Nome/GitHub]
