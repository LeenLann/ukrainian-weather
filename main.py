import weather
import consolHelper.screen as cHs
import consolHelper.textHelper as cHt
import consolHelper.keyboard as cHk


cities = {"Kyiv":           [(8,47),  "down", None], 
          "Lviv":           [(10,10), "down", None],
          "Odesa":          [(22,48), "up"  , None], 
          "Kharkiv":        [(10,86), "down", None],
          "Zaporizhzhia":   [(18,70), "right","up"],
          "Donetsk":        [(18,94), "down", None],
          "Luhansk":        [(16,105),"down", None],
          "Vinnytsia":      [(13,35), "down", None],
          "Chernivtsi":     [(16,22), "up", None],
          "Ternopil":       [(11,18), "up", "down"],
          "Ivano-Frankivsk":[(14,16), "up", None],
          "Sumy":           [(7,73),  "down", None],
          "Poltava":        [(11,73), "down", None],
          "Cherkasy":       [(12,53), "down", None],
          "Rivne":          [(8,21),  "up", None],
          "Khmelnytskyi":   [(12,26), "up", None],
          "Zhytomyr":       [(9,34),  "up", None],
          "Chernihiv":      [(3,54),  "down", None],
          "Uzhhorod":       [(15,1),  "right", "down"],
          "Lutsk":          [(7,14),  "up", None],
          "Mykolaiv":       [(20,54), "up", None],
          "Kherson":        [(22,61), "down", None],
          "Kropyvnytskyi":  [(16,56), "down", None],
          "Dnipropetrovsk": [(15,68), "right", "up"],
          "Simferopol":     [(29,71), "up", None],
          "Sevastopol":     [(31,68), "right", "down"],
          }

gets = {
"temp": "s..main/s..temp",
"wind_direction": "s..wind/s..deg",
"wind_speed": "s..wind/s..speed",
"weather": "s..weather/i..0/s..main"}
city_weather = weather.Weather("")
for city, datas in cities.items():
    city_weather.update(city)
    data_weather = city_weather.get_dict(gets)
    data_weather["temp"] = round(data_weather["temp"], 2)
    data_weather["wind_direction"] = weather.getDirection(data_weather["wind_direction"])
    data_weather["wind_speed"] =  round(data_weather["wind_speed"] *0.51444, 1)
    datas.append(data_weather)




uk_map = []
with open("ASCII Ukrain.txt", 'r') as file:
    for r, line in enumerate(file):
        uk_map.append(line)

dirToWind={'N': ['@ ', ' |'], 'NE': ['/@'], 'E': ['_@'], 'ES': ['\\@'], 'S': ['|', ' @'], 'WS': ['@/'], 'W': ['@_'], 'WN': ['@\\']}

wToIm = {'Clouds': [" _ ",r"{_}"], 'Rain': [" _ ",r"{_}", "'''"], 'Clear': ["*"]}



def shift(coords, lenth,  direction = None):
    r, c = coords
    if direction == "down":
        c-= lenth//2
        r+=1
    elif direction == "up":
        c-= lenth//2
        r-=1
    elif direction == "right":
        c+= 2
    elif direction == "left":
        c-=lenth+1
    else: 
        c-= lenth//2
    return max(r, 0), max(c, 0)

instruction =         [ "╔══════════════════════════╗",
                        "║         commands         ║",
                        "╟──────────────────────────╢",
                        "║press q - exit            ║",
                        "║press c - city's names    ║",
                        "║press s - show weather    ║",
                        "║press w - show wind       ║",
                        "║press t - show temperature║",
                        "║press u - update data     ║",
                        "╚══════════════════════════╝"]

screen = cHs.init()

def show_cities():
    screen.pasteRectangle(uk_map, 0, 0)
    screen.pasteRectangle(instruction, 19, 1)
    for city, datas in cities.items():
        text = city
        r, c = shift(datas[0], len(text), datas[1])
        screen.pasteRectangle([text], r, c)


def shift_wind_image(coords, wind_direction, direction = None):
    r, c = coords
        
def show_weather():
    screen.pasteRectangle(uk_map, 0, 0)
    screen.pasteRectangle(instruction, 19, 1)
    for city, datas in cities.items():
        city_weather = datas[3]["weather"]
        r, c = datas[0]

        nr, nc = shift(datas[0], len(city), datas[1])
        image = wToIm[city_weather]
        
        d=0
        if nr-r == 1: d = 1

        screen.pasteRectangle(wToIm[city_weather], r-len(image)//2-d, c-len(image[0])//2)
        
        screen.pasteRectangle([city], nr, nc)

def show_wind():
    screen.pasteRectangle(uk_map, 0, 0)
    screen.pasteRectangle(instruction, 19, 1)
    for city, datas in cities.items():
        direction = datas[3]["wind_direction"]
        image = dirToWind[direction]
        speed = datas[3]["wind_speed"]

        r, c = datas[0]
        if direction == "N" or direction == "S":
            if datas[1] == "down": r -= 1

        text = f"{speed}m/s"
        screen.pasteRectangle(image, r, c)
        nr, nc = shift(datas[0], len(text), datas[1])
        screen.pasteRectangle([text], nr, nc)


temperature_instruction =[  "╔══════════════════════════╗",
                            "║       Choose scale       ║",
                            "║press C - Celsius scale   ║",
                            "║press F - Fahrenheit scale║",
                            "║press K - Kelvin scale    ║",
                            "╚══════════════════════════╝"]

temperature_mode = "F" 
def show_temperature():
    screen.pasteRectangle(uk_map, 0, 0)
    screen.pasteRectangle(instruction, 19, 1)
    screen.pasteRectangle(temperature_instruction, 1, 80)
    for city, datas in cities.items():
        r, c = shift(datas[0], len(city), datas[1])
        screen.pasteRectangle([city], r, c)
        
        temperature = datas[3]["temp"]
        if temperature_mode == "C":
            temperature = round(temperature - 273.15,1)
        elif temperature_mode == "F":
            temperature = round(((temperature - 273.15) * 9/5) + 32, 1)
        elif temperature_mode == "K":
            pass
        else: raise ValueError (f"що це: {temperature_mode}")
        text = f"{temperature}"+temperature_mode+"°"
        r, c = shift(datas[0], len(text), datas[2])
        screen.pasteRectangle([text], r, c)


updating_menu = [
    "╔═Updating═════════════════╗",
    "║                          ║",
    "╚══════════════════════════╝",
]

def update():
    screen.pasteRectangle(updating_menu, 30, 1)
    comp_nums = 0
    for city, datas in cities.items():
        city_weather.update(city)
        data_weather = city_weather.get_dict(gets)
        data_weather["temp"] = round(data_weather["temp"], 2)
        data_weather["wind_direction"] = weather.getDirection(data_weather["wind_direction"])
        data_weather["wind_speed"] =  round(data_weather["wind_speed"] *0.51444, 1)
        datas[3] = data_weather
        comp_nums+=1
        screen.pasteRectangle(["█"*comp_nums], 31, 2)
        print("", end="", flush=True)


import time

current_mode = ""
choose_mode = "cities"

keyboard = cHk.keyboard
while True:
    keyboard.update()
    if keyboard.isPress():
        if keyboard.isPress(cHk.q): break
        elif keyboard.isPress(cHk.c): choose_mode = "cities"
        elif keyboard.isPress(cHk.s): choose_mode = "weather"
        elif keyboard.isPress(cHk.w): choose_mode = "wind"
        elif keyboard.isPress(cHk.t): choose_mode = "temperature"
        elif keyboard.isPress(cHk.u):
            update()
            current_mode = ""

        elif current_mode == "temperature" and keyboard.isPress(cHk.C):
            temperature_mode = "C"
            show_temperature()
        elif current_mode == "temperature" and keyboard.isPress(cHk.K):
            temperature_mode = "K"
            show_temperature()
        elif current_mode == "temperature" and keyboard.isPress(cHk.F):
            temperature_mode = "F"
            show_temperature()

    if current_mode != choose_mode:
        current_mode = choose_mode
        if current_mode == "cities":
            show_cities()
        elif current_mode == "weather":
            show_weather()
        elif current_mode == "wind":
            show_wind()
        elif current_mode == "temperature":
            show_temperature()
        else:
            raise ValueError (f"що за хуйня: {current_mode}")
    
    print("", end="", flush=True)
