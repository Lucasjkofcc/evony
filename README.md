# Evony Automação

Automação para o jogo **Evony** usando reconhecimento de imagem e controle do mouse/teclado.

## Dependências

* `pyautogui`
* `pydirectinput`
* `Pillow`

## Como usar

Rode o jogo no **emulador oficial da Google**, com a janela em tela cheia.

### Com `uv`

```bash
uv sync
uv run main.py
```

### Com Python + pip

```bash
pip install -r requirements.txt
python main.py
```

## ⚠️ ATENÇÃO

Este código foi feito para **1920x1080 (1080p)**.

Você provavelmente vai precisar alterar as coordenadas no código para funcionar corretamente na sua tela.

## Como pegar as coordenadas?

Rode estes comandos:

```bash
pip install pyautogui
python
```

Depois, no Python:

```python
import pyautogui
pyautogui.mouseInfo()
```

Mova o mouse para as posições desejadas e pressione **F2** para copiar as coordenadas.

Depois, cole as coordenadas no código.

## Bugs?

Encontrou algum problema?

Abra uma **Issue** ou faça um **Pull Request**.

Provavelmente, vou arrumar.
