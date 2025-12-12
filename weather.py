import requests

def findeFromPath(dict: dict, path: str): # шлях це послідовність ключів вигляду: t..key/... , де t - тип ключа(s-string, i - integer), key - сам ключ ps: можливо краще було зробити автоматичне визначення типу
    keys = path.split("/")
    result = dict
    for getkey in keys:
        keyType, key = getkey.split("..")   
        if keyType == "s": pass
        elif keyType == "i": key = int(key)

        result = result[key]
    return result

windDirs = ['N', 'NE', 'E', 'ES', 'S', 'WS', 'W', 'WN']
def getDirection(angle):
    l = len(windDirs)
    a0 = 360/l/2
    return windDirs[int((a0+angle) // (a0*2) % l)]

get = {
"temp": "s..main/s..temp",
"directWind": "s..wind/s..deg",
"speedWind": "s..wind/s..speed",
"windGust": "s..wind/s..gust",
"weather": "s..weather/i..0/s..main"}
class Weather:
    def update(self, city):
        self.city = city
        key = '2ffda98bfbe8f5d17280fa7d817d1e2b'
        data = requests.get(
        f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={key}")
        self.data = eval(data.text)
    
    def __init__(self, city):
        self.data = {}
        self.city = ""
        self.update(city)
    
    def get_dict(self, request: dict[str, str]):
        ansver = {}
        for key, path in request.items():
            ansver[key] = findeFromPath(self.data, path)
        return ansver
    
    def get(self, path):
        return findeFromPath(self.data, path)
    