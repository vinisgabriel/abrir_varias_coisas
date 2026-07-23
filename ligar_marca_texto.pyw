import ctypes
import time
import keyboard

# Constantes da API do Windows
VK_NUMLOCK = 0x90
KEYEVENTF_EXTENDEDKEY = 0x0001
KEYEVENTF_KEYUP = 0x0002

# Espera os 2 minutos (120 segundos) após o PC iniciar
time.sleep(120)

# Dispara o atalho exato do PowerToys de forma limpa
keyboard.send('windows+shift+h')

time.sleep(1)

def numlock_esta_ativo():
    # Verifica o estado real do NumLock no Windows
    return ctypes.windll.user32.GetKeyState(VK_NUMLOCK) & 1

def forcar_numlock_ligado():
    # Simula o pressionar e soltar da tecla NumLock via API nativa (mais confiável que pyautogui)
    ctypes.windll.user32.keybd_event(VK_NUMLOCK, 0x45, KEYEVENTF_EXTENDEDKEY | 0, 0)
    ctypes.windll.user32.keybd_event(VK_NUMLOCK, 0x45, KEYEVENTF_EXTENDEDKEY | KEYEVENTF_KEYUP, 0)

# Se NÃO estiver ativo (ou seja, está desligado), ele força a ativação
if not numlock_esta_ativo():
    forcar_numlock_ligado()