import pyautogui as pg
import time
import random
import pydirectinput
def ctrl_a():
    pydirectinput.keyDown('ctrl')
    pydirectinput.press('a')
    pydirectinput.keyUp('ctrl')
bixos = [
    "bruxa.jpeg",
    "carberus.jpeg",
    "carberus2.jpeg",
    "cavaleiro.jpeg",
    "golem.jpeg",
    "golem2.jpeg",
    "golem3.png",
    "jonmu.jpeg",
    "mastodonte.jpeg",
    "pan.jpeg",
    "pan2.jpeg",
    "ruina.jpeg",
    "ruina2.jpeg"
]
time.sleep(4)

while True:
    try:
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
            "borda.png",
            confidence=0.6,
            grayscale=True
        )

        if borda:
            print("Borda encontrada!")

            pg.click(966, 847)
            time.sleep(0.2)

            pg.click(909, 566)
            time.sleep(0.2)

            pg.click(797, 979)

            ctrl_a()
            time.sleep(0.2)
            pydirectinput.press('backspace')

            num_x = random.randint(100, 1000)
            num_y = random.randint(100, 1000)

            pydirectinput.write(str(num_x))

            pg.click(1798, 984)
            time.sleep(0.2)

            pg.click(1111, 576)

            ctrl_a()
            time.sleep(0.2)
            pydirectinput.press('backspace')

            pydirectinput.write(str(num_y))

            pg.click(1798, 984)
            time.sleep(0.2)

            pg.click(967, 642)

    except Exception as e:
        print("Erro:", e)
        time.sleep(1)