import pyautogui as pg
import time
import random
import pydirectinput
#pg.MINIMUM_SLEEP = 0
#pg.MAXIMUM_SLEEP = 0
bixos = ["bruxa.jpeg", "carberus.jpeg", "carberus2.jpeg", "cavaleiro.jpeg", "gole.jpeg", "golem2.jpeg", "golem3.jpeg","jonmu.jpeg", "mastodonter.jpeg", "pan.jpeg", "pan2.jpeg", "ruina.jpeg", "ruina2.jpeg"]
time.sleep(4)

def main():
    while True:
        #scrola pra cima o mapa
        pg.mouseDown(button='left')

        pos = pg.position()
        pg.moveTo(pos.x, pos.y + 800)

        pg.mouseUp(button='left')
        pg.moveTo(pos)
        #tempo pra carregar e esperar
        time.sleep(3)
        #COISA FEIA HORRIVEL
        for i in range(13):
            if pg.locateOnScreen(bixos[i], confidence=0.7):
                pg.click(pg.locateOnScreen(bixos[i], confidence=0.7))
        #ir para lugar aleatorio
        if pg.locateOnScreen("borda.png", confidence=0.6, grayscale=True):

            pg.click(966,847)
            time.sleep(0.2)
            pg.click(909,566)
            time.sleep(0.2)
            pg.click(797,979)
            #apaga as cordenadas que ta
            #PORQUE ISSO NÂO É UMA FUNÇÂO? OQUE EU TAVA FAZENDO A DOIS MESES ATRAS?????????????????????
            pydirectinput.keyDown('ctrl')
            pydirectinput.keyDown('a')
            pydirectinput.keyUp('ctrl')
            pydirectinput.keyUp('a')
            time.sleep(0.2)
            pydirectinput.press('backspace')
            #gera cordenadas
            num_x = random.randint(100,1000)
            num_y = random.randint(100, 1000)
            #converte pra string e coloca as cordenadas x
            pydirectinput.write(str(num_x))
            #clica ok (1798,984)
            pg.click(1798,984)
            time.sleep(0.2)
            pg.click(1111,576)
            #faz a mesma coisa pra y
            #.................................................................................
            pydirectinput.keyDown('ctrl')
            pydirectinput.keyDown('a')
            pydirectinput.keyUp('ctrl')
            pydirectinput.keyUp('a')
            time.sleep(0.2)
            pydirectinput.press('backspace')
            pydirectinput.write(str(num_y))
            #da ok e vai pras cordenadas
            pg.click(1798,984)
            time.sleep(0.2)
            pg.click(967,642)
#roda o programa
while True:
    try:
        main()
    except pg.ImageNotFoundException:
        pass