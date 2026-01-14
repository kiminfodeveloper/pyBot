import pyautogui
import time
import random
import math
import threading
import sys
from dataclasses import dataclass
from typing import Optional, Tuple

# Tenta importar keyboard para funcionalidades extras de interrupção
try:
    import keyboard
    KEYBOARD_AVAILABLE = True
except ImportError:
    KEYBOARD_AVAILABLE = False


@dataclass
class BotConfig:
    """Armazena as configurações de execução do bot."""
    coords_action1: Tuple[int, int] = (990, 253)
    coords_action2: Tuple[int, int] = (1316, 480)
    wait_time: int = 30
    max_errors: int = 3


class HumanoidBot:
    """
    Um bot que simula interações humanas para automação de cliques.
    """
    
    def __init__(self, config: BotConfig):
        self.config = config
        self.running = False
        self._stop_event = threading.Event()
        
        # Configurações iniciais do PyAutoGUI
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.01

    def _human_movement(self, x_dest: int, y_dest: int, duration: Optional[float] = None) -> bool:
        """Move o mouse de forma natural usando curvas de interpolação e tremores sutis."""
        screen_w, screen_h = pyautogui.size()
        if not (0 <= x_dest <= screen_w and 0 <= y_dest <= screen_h):
            print(f"❌ Coordenadas ({x_dest}, {y_dest}) fora da tela!")
            return False

        pyautogui.FAILSAFE = False # Desabilita temporariamente para controle total da curva
        try:
            x_start, y_start = pyautogui.position()
            dist = math.sqrt((x_dest - x_start)**2 + (y_dest - y_start)**2)
            
            if duration is None:
                duration = min(max(dist / 1000, 0.3), 1.5)
            
            steps = max(int(dist / 40), 10)
            
            for i in range(steps + 1):
                if self._stop_event.is_set(): break
                
                t = i / steps
                # Ease-in-out curve
                t_smooth = t * t * (3 - 2 * t)
                
                curr_x = x_start + (x_dest - x_start) * t_smooth
                curr_y = y_start + (y_dest - y_start) * t_smooth
                
                # Adiciona micro-tremores (ruído natural)
                if 0 < i < steps:
                    curr_x += random.uniform(-1.5, 1.5)
                    curr_y += random.uniform(-1.5, 1.5)
                
                pyautogui.moveTo(curr_x, curr_y)
                time.sleep(duration / steps)
                
            return True
        except Exception as e:
            print(f"❌ Erro no movimento: {e}")
            return False
        finally:
            pyautogui.FAILSAFE = True

    def human_click(self, x: int, y: int) -> bool:
        """Realiza um movimento humano seguido de um clique realista."""
        if self._human_movement(x, y):
            time.sleep(random.uniform(0.1, 0.25))
            pyautogui.mouseDown()
            time.sleep(random.uniform(0.06, 0.14))
            pyautogui.mouseUp()
            return True
        return False

    def _is_safe_position(self) -> bool:
        """Evita os cantos da tela para não ativar o failsafe do sistema ou do pyautogui."""
        x, y = pyautogui.position()
        w, h = pyautogui.size()
        margin = 10
        return margin < x < (w - margin) and margin < y < (h - margin)

    def _interruptible_sleep(self, seconds: float):
        """Espera por um período permitindo interrupção imediata."""
        variation = seconds * 0.1
        actual_time = seconds + random.uniform(-variation, variation)
        
        start_time = time.time()
        while time.time() - start_time < actual_time:
            if self._stop_event.is_set():
                break
            
            # Pequenos movimentos aleatórios do mouse enquanto espera (simula impaciência/presença)
            if random.random() < 0.05:
                if self._is_safe_position():
                    px, py = pyautogui.position()
                    pyautogui.moveTo(px + random.randint(-2, 2), py + random.randint(-2, 2), duration=0.2)
            
            time.sleep(min(0.5, actual_time))

    def stop(self):
        """Sinaliza a parada do bot."""
        print("\n🛑 Comando de parada recebido...")
        self._stop_event.set()
        self.running = False

    def run(self):
        """Loop principal de execução."""
        self.running = True
        self._stop_event.clear()
        
        print(f"\n� Iniciando bot com intervalo de ~{self.config.wait_time}s")
        print("💡 Dica: Mova o mouse para o canto superior esquerdo para EMERGÊNCIA.")
        
        cycle = 1
        consecutive_errors = 0
        
        try:
            while not self._stop_event.is_set():
                print(f"\n🔄 [CICLO {cycle}]")
                
                # Ação 1 (ex: Like)
                print(f"🎯 Executando ação em {self.config.coords_action1}...")
                if not self.human_click(*self.config.coords_action1):
                    consecutive_errors += 1
                else:
                    consecutive_errors = 0
                
                if self._stop_event.is_set() or consecutive_errors >= self.config.max_errors:
                    break
                
                # Pausa entre ações dentro do mesmo vídeo
                self._interruptible_sleep(random.uniform(1.2, 3.5))
                
                # Ação 2 (ex: Scroll/Next)
                print(f"🎯 Executando ação em {self.config.coords_action2}...")
                if not self.human_click(*self.config.coords_action2):
                    consecutive_errors += 1
                
                if self._stop_event.is_set() or consecutive_errors >= self.config.max_errors:
                    break

                cycle += 1
                print(f"✅ Ciclo concluído. Aguardando próximo conteúdo...")
                self._interruptible_sleep(self.config.wait_time)

        except pyautogui.FailSafeException:
            print("\n⚠️ Interrupção por FailSafe detectada!")
        except Exception as e:
            print(f"\n❌ Erro crítico: {e}")
        finally:
            self.stop()
            print(f"🏁 Finalizado após {cycle-1} ciclos.")


class Interface:
    """Gerencia a interface de linha de comando."""
    
    @staticmethod
    def get_coords_interactively(label: str) -> Tuple[int, int]:
        print(f"\n📍 Configurando: {label}")
        print("Posicione o mouse e pressione ENTER no terminal...")
        input()
        x, y = pyautogui.position()
        print(f"✅ Capturado: ({x}, {y})")
        return x, y

    @staticmethod
    def show_mouse_pos():
        print("\n--- Modo de Descoberta ---")
        print("Pressione CTRL+C para capturar a posição atual e voltar.")
        try:
            while True:
                x, y = pyautogui.position()
                print(f"\rX: {x:4d} | Y: {y:4d}", end="", flush=True)
                time.sleep(0.1)
        except KeyboardInterrupt:
            x, y = pyautogui.position()
            print(f"\n✅ Posição capturada: ({x}, {y})")
            return x, y

    def start_menu(self):
        print("======================================")
        print("   HUMAN-LIKE SHORTS AUTO-CLICKER     ")
        print("======================================")
        
        config = BotConfig()
        
        while True:
            print("\n1. Iniciar Bot (Configs atuais)")
            print("2. Configurar Coordenadas")
            print("3. Descobrir Coordenadas (Live)")
            print("4. Alterar Intervalo")
            print("5. Sair")
            
            option = input("\nEscolha: ").strip()
            
            if option == "1":
                bot = HumanoidBot(config)
                
                # Thread para monitorar teclado se disponível
                if KEYBOARD_AVAILABLE:
                    threading.Thread(target=lambda: keyboard.wait('pause'), daemon=True).start()
                    # Nota: simplificado para o exemplo, poderia ser mais robusto
                
                bot.run()
            elif option == "2":
                c1 = self.get_coords_interactively("Ação 1 (Like)")
                c2 = self.get_coords_interactively("Ação 2 (Próximo)")
                config.coords_action1, config.coords_action2 = c1, c2
            elif option == "3":
                self.show_mouse_pos()
            elif option == "4":
                try:
                    val = int(input("Novo intervalo (segundos): "))
                    config.wait_time = max(5, val)
                except ValueError:
                    print("❌ Valor inválido.")
            elif option == "5":
                break


if __name__ == "__main__":
    app = Interface()
    app.start_menu()