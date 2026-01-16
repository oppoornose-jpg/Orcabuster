import os
from colorama import Fore, Style, init
import requests
import threading
from concurrent.futures import ThreadPoolExecutor
import time
import asyncio
import aiohttp
init(autoreset=True)  # هذا يخلي اللون يرجع عادي بعد الطباعة
owis = (Fore.CYAN + "Owis")


def boot():
    print("started")
    os.system("clear")
    print("started")
    print(Fore.LIGHTBLUE_EX + "AUTHOUR:", owis)
    
boot()

while True:
    name = input(
        "just for using this tool you agree that is for educational purposes only "
        "if you agree press enter, else Ctrl+Z"
    )
    if name == "":
        break  # ضغط Enter فقط
    else:
        print("\033[91mPlease press Enter only!\033[0m")  # رسالة باللون الأحمر

RED = "\033[91m"
RESET = "\033[0m"
print(Fore.YELLOW + "warning")
print(RED + " you agreed using tool for educational purposes only " + RESET, name)

host = input("target host or url: ")

if not host.startswith(("http://", "https://")):
    host = "https://" + host
    
if not host:
    print(Fore.RED + "you should enter target host or url")
    host = input("target full url: ")
    time.sleep(3)
if not host:
    print(Fore.RED + "you should enter url")
    host = input("target full url: ")
    
if not host:
     print(Fore.RED+ "you should enter url")
     host = input("target full url: ")
     
r = requests.get(host)
print("status ",r.status_code)

password = input("wordlist file: ")
if not password:
    print(Fore.RED + "You should enter an paths file")
    password = input("wordlist file: ") 

base = host.rstrip("/") + "/"
print("trying with "+ host ,password)
sem = asyncio.Semaphore(30)   # عدد الطلبات المتزامنة (خفيف على الجهاز)

async def check(session, p):
    async with sem:
        try:
            async with session.get(base + p.strip(), timeout=aiohttp.ClientTimeout(total=5)) as r:
                if r.status == 200:
                    print(f"{Fore.GREEN}{base+p.strip()} {r.status}{Fore.RESET}")
        except:
            pass

async def run():
    connector = aiohttp.TCPConnector(limit=0)  # خليه مفتوح، التحكم بالـ sem
    async with aiohttp.ClientSession(connector=connector) as session:
        with open(password, errors="ignore") as f:
            batch = []
            batch_size = 60

            for line in f:
                batch.append(line)
                if len(batch) == batch_size:
                    await asyncio.gather(*(check(session, p) for p in batch))
                    batch.clear()

            # أي باقي
            if batch:
                await asyncio.gather(*(check(session, p) for p in batch))

asyncio.run(run())
