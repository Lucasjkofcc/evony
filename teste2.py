import pyautogui as pg
import time

time.sleep(5)

while True:
    try:
        pos = pg.locateOnScreen("borda.png", confidence=0.6)
        print("ACHOU:", pos)
    except Exception as e:
        print("ERRO:", repr(e))

    time.sleep(1)