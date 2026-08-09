import pyautogui as pg
import time
import random
import pydirectinput
from pathlib import Path

def ctrl_a():
    pydirectinput.keyDown('ctrl')
    pydirectinput.press('a')
    pydirectinput.keyUp('ctrl')

def apagar_cordenadas():
    ctrl_a()
    time.sleep(0.2)
    pydirectinput.press('backspace')

HERE = Path(__file__).resolve().parent
IMAGES_DIR = HERE / "images"

bixos = [
    str(IMAGES_DIR / "bruxa.jpeg"),
    str(IMAGES_DIR / "carberus.jpeg"),
    str(IMAGES_DIR / "carberus2.jpeg"),
    str(IMAGES_DIR / "cavaleiro.jpeg"),
    str(IMAGES_DIR / "golem.jpeg"),
    str(IMAGES_DIR / "golem2.jpeg"),
    str(IMAGES_DIR / "golem3.png"),
    str(IMAGES_DIR / "jonmu.jpeg"),
    str(IMAGES_DIR / "mastodonte.jpeg"),
    str(IMAGES_DIR / "pan.jpeg"),
    str(IMAGES_DIR / "pan2.jpeg"),
    str(IMAGES_DIR / "ruina.jpeg"),
    str(IMAGES_DIR / "ruina2.jpeg"),
]
print("Rodando. Pressione Ctrl+C para parar.")
#Tempo pra abrir o jogo. Ajustavel
time.sleep(4)
def main():
        # Scrola o mapa
        pg.mouseDown(button='left')
        pos = pg.position()
        pg.moveTo(pos.x, pos.y + 800)
        pg.mouseUp(button='left')
        pg.moveTo(pos)

        time.sleep(3)

        # Procura os monstros
        for img in bixos:
            try:
                pos = pg.locateOnScreen(img, confidence=0.7)
                if pos:
                    pg.click(pg.center(pos))
            except pg.ImageNotFoundException:
                pass
        print("Terminou de procurar os bixos")

        # Procura a borda
        borda = pg.locateOnScreen(
            str(IMAGES_DIR / "borda.png"),
            confidence=0.6,
            grayscale=True
        )

        if borda:
            print("Borda encontrada!")
            #Mapa
            pg.click(966, 847)
            time.sleep(0.2)

            pg.click(909, 566)
            time.sleep(0.2)

            pg.click(797, 979)
            # Apaga as coordenadas que estavam no X
            apagar_cordenadas()

            num_x = random.randint(100, 1000)
            num_y = random.randint(100, 1000)
            # Escreve numero random no X
            pydirectinput.write(str(num_x))

            pg.click(1798, 984)
            time.sleep(0.2)

            pg.click(1111, 576)
            apagar_cordenadas()
            # Faz a mesma coisa para Y
            pydirectinput.write(str(num_y))

            pg.click(1798, 984)
            time.sleep(0.2)

            pg.click(967, 642)
while True:
    try:
        main()
    except KeyboardInterrupt:
        print("Programa encerrado pelo usuário.")
        break
    except Exception as e:
        print("Erro:", e)
        time.sleep(1)