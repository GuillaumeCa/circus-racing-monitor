import time
import os
import re
import math
import configparser

import mss
import mss.tools
from PIL import Image
import pytesseract

import requests

import win32gui

os.environ["PATH"] = os.environ["PATH"] + ";C:\Program Files\Tesseract-OCR"


config = configparser.ConfigParser()
config.read('config.cfg')

base_url=config["server"]["url"]
checkpoint_save=config["debug"].getboolean("checkpoint_save")
checkpoint_save_distance = int(config["debug"]["checkpoint_save_distance"])

resolution_width = int(config["screen"]["resolution_width"])
resolution_height = int(config["screen"]["resolution_height"])

delta_time_s=float(config["debug"]["delta_time_s"])

offset = 30

last_pos=None

def run():
    global last_pos
    connect()
    enter_race()
    print("Circus Racing Monitor is running...")
    print("Start Star Citizen to start monitoring your positions")

    while True:

        active_win = win32gui.GetForegroundWindow()
        window_title = win32gui.GetWindowText(active_win)

        if window_title.strip() == "Star Citizen":
            t1 = time.time()

            with mss.mss() as sct:
                mon = sct.monitors[0]
                width = 0.208 * resolution_width #800
                top = 0.027 * resolution_height #60 + offset

                monitor = {"top": top, "left": mon["width"] - width, "width": width, "height": 20}
                capture = sct.grab(monitor)
                mss.tools.to_png(capture.rgb, capture.size, output="capture.png")

            capture = Image.open('capture.png')

            text = pytesseract.image_to_string(capture, lang='eng', config='--psm 7')

            print(text)
            pos = parse_pos(text)
            
            print("duration", time.time() - t1)
            if pos:
                if not last_pos:
                    last_pos = pos
                    write_checkpoint(pos)
                else:
                    if calculate_distance(last_pos, pos) > checkpoint_save_distance and checkpoint_save:
                        write_checkpoint(pos)
                        last_pos = pos
                
                send_position(pos)

            time.sleep(delta_time_s)


def connect():
    if not config['auth']['token']:
        print("Creating player account...")
        res = requests.post(f"{base_url}/player", json={ "name": config["auth"]["user"] })
        token = res.json()
        config['auth']['token'] = token
        save_config()
    else:
        print("Connected")


pattern = r"Pos:\s*([+-]?\d+(?:\.\d+)?)km\s+([+-]?\d+(?:\.\d+)?)km\s+([+-]?\d+(?:\.\d+)?)km"
def parse_pos(text: str):
    text = text.replace(',', '.')
    match = re.search(pattern, text)
    if match:
        x, y, z = map(float, match.groups())
        return [x * 1000, y * 1000, z * 1000]
    else:
        print("Position not found")
        return None

def write_checkpoint(pos):
    with open('checkpoints.txt', 'a') as f:
        pos_str = ":".join([str(k) for k in pos])
        f.write(f"{pos_str}\n")

def calculate_distance(pos1, pos2):
    return math.sqrt(
        (pos1[0] - pos2[0]) ** 2 + (pos1[1] - pos2[1]) ** 2 + (pos1[2] - pos2[2]) ** 2
    )

def enter_race():
    res = requests.post(f"{base_url}/race/player/register", headers={
        "x-token": f"{config['auth']['username']}:{config['auth']['token']}"
    })
    if res.status_code == 200:
        print("Entered race")
    elif res.status_code == 404:
        print("No current race")
    else:
        print("error", res.status_code, res.text)

def send_position(positions):
    pos_str = ":".join([str(k) for k in positions])
    res = requests.put(f"{base_url}/race/player?position={pos_str}", headers={
        "x-token": f"{config['auth']['username']}:{config['auth']['token']}"
    })
    print(res.status_code, res.text)

def save_config():
    with open('config.cfg', 'w') as configfile:
        config.write(configfile)

run()