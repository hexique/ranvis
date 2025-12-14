# ranvis
import json
from colorama import Fore
from random import randint
from time import sleep, time, ctime

i = 0
data = {}

used = [0]
unused = [0]

logs = []
all = []

diapason = int(input("range:\n"))
unused_nums = list(range(1, diapason + 1))

def sort(dictionary):
    return dict(sorted(dictionary.items(), key=lambda item: item[1], reverse=True))

def padEnd(string, length: int):
    string = str(string)

    while len(string) < length + 1:
        string += " "

    return string

def findKey(dict, value):
    result = []

    for element in list(dict.items()):
        if element[1] == value: result.append(str(element[0]))
    return result

LAUNCH_TIME = time()
while len(unused_nums) != 0:
    sleep(0.0001)
    i += 1
    num = randint(1, diapason)
    logs.append(num)
    if num in data.keys():
        data[num] += 1
        unused.append(i)
        print(Fore.GREEN, end="")
    else:
        data[num] = 1
        del unused_nums[unused_nums.index(num)]
        used.append(i)
        print(Fore.RED, end="")
    data = sort(data)
    all.append({
        "i": i,
        "num": num,
        "repeated": data[num],
        "percentage": 1 - len(unused_nums)/diapason,
        "total": len(unused_nums),
        "last-used": used[-1],
        "last-used-dif": i - used[-1],
        "last-unused": unused[-1],
        "last-unused-dif": i - unused[-1],
        "max": list(data.values())[0],
})
    print(f"{padEnd(f'{i}.', 6)} {padEnd(num, len(str(diapason)))} | {padEnd(data[num], 3)} | {padEnd(f'{round((1 - len(unused_nums)/diapason) * 100, 2)}%', 5)} {padEnd(f'({diapason - len(unused_nums)} / {diapason})', len(str(diapason)) * 2 + 5)}\
{Fore.WHITE} {Fore.BLACK}un = {padEnd(f'{used[-1]} ({i - used[-1]})', len(str(diapason)) + 6)} {Fore.WHITE}|{Fore.BLACK} us = {padEnd(f'{unused[-1]} ({i - unused[-1]})', len(str(diapason)) + 6)} {Fore.WHITE}|{Fore.BLACK} max = {padEnd(list(data.values())[0], len(str(diapason)))}")
    
print(f"""{Fore.BLACK}
programm has finished in {Fore.WHITE}{i}{Fore.BLACK} steps and {Fore.WHITE}{round(time() - LAUNCH_TIME, 2)}s{Fore.BLACK}

maximal value: {Fore.WHITE}{list(data.keys())[0]} : {list(data.values())[0]}{Fore.BLACK}
minimal value: {Fore.WHITE}{list(data.keys())[-1]} : {list(data.values())[-1]}{Fore.BLACK}
""")

stats = {}

for element in list(data.values()):
    if element in stats.keys():
        stats[element] += 1
    else:
        stats[element] = 1

stats = sort(stats)

print(f"""{Fore.WHITE}stats
      """)

print(f'{Fore.BLACK}{padEnd(f"num", 3)} {Fore.WHITE}|{Fore.BLACK} {Fore.BLACK}value{Fore.WHITE}')

for element in list(stats.items()):
    print(f'{Fore.BLACK}{padEnd(f"{element[0]}", 3)} {Fore.WHITE}|{Fore.BLACK} {round(element[1] / diapason * 100, 2)}%{Fore.WHITE} ({element[1]}) ', end='')
    if element[1] <= 4:
        print(f'({"; ".join(findKey(data, element[0]))})')
    else:
        print()

OUTPUT_DATE = f'{ctime(LAUNCH_TIME).split(" ")[2]}-{(None, "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec").index(ctime(LAUNCH_TIME).split(" ")[1])}-{ctime(LAUNCH_TIME).split(" ")[4]}'

savings = ["logs", "data", "stats", "used", "all", "exit"]
while True:
    save = input(f"{Fore.BLACK}what do you want to save?\n{Fore.WHITE}({Fore.BLACK}{f'{Fore.WHITE}/{Fore.BLACK}'.join(savings)}{Fore.WHITE})\n")
    try:
        save = savings[int(save) - 1]
    except NameError:
        save = savings.index(save.toLowerCase())
    except Exception as e:
        print(e)
        continue
    if save == "exit": 
        print("ok")
        quit()
    try:
        savings.remove(save)
        if save in savings: continue
        if save == "logs":
            CONTENT = logs

        elif save == "data":
            CONTENT = data

        elif save == "stats":
            CONTENT = stats

        elif save == "used":
            CONTENT = used

        elif save == "all":
            CONTENT = all

        if(type(CONTENT) is dict):
            INDENT = 0
        else:
            INDENT = 4

        with open(f"data-{save} {OUTPUT_DATE}.json", "w", encoding="utf-8") as f:
            json.dump(CONTENT, f, indent=INDENT)
        print(f"{Fore.WHITE}done")
    except Exception as e:
        print(e)
        continue