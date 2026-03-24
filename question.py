import random

#Короткая функция для удобства записи.
def rnd(parameter2):
    lb = int("1"+"0"*(int(parameter2)-1))
    hb = int("1"+"0"*(int(parameter2)))-1
    return random.randint(lb, hb)

signs_list = ["+", "-", "*", "/"]
#Первый тип заданий(Уравнения)
def question1_generation(parameter2, parameter3):
    ready_exesizes = ""
    exercises2 = [
        f"{rnd(parameter2)}x + {rnd(parameter2)} = {rnd(parameter2)}x + {rnd(parameter2)}",
        f"{rnd(parameter2)}(x + {rnd(parameter2)}) + {rnd(parameter2)} = {rnd(parameter2)}(x - {rnd(parameter2)}) + {rnd(parameter2)}",
        f"{rnd(parameter2)}(x - {rnd(parameter2)}) = {rnd(parameter2)}(x + {rnd(parameter2)})",
        f"{rnd(parameter2)}x + {rnd(parameter2)}x - {rnd(parameter2)} = {rnd(parameter2)}x - {rnd(parameter2)}x + {rnd(parameter2)}",
        f"{rnd(parameter2)}(x + {rnd(parameter2)}) - {rnd(parameter2)}(x - {rnd(parameter2)}) = {rnd(parameter2)}",
        f"{rnd(parameter2)}a + {rnd(parameter2)} = {rnd(parameter2)}(a - {rnd(parameter2)})"
    ]
    for i in range(parameter3):
        ready_exesizes += random.choice(exercises2)+"\n"
    print(ready_exesizes)
    return ready_exesizes
    
#Второй тип заданий(Выражения)
def question2_generation(parameter2, parameter3):
    counting_simvols = ["+", "-", "*"]
    ready_exesizes = ""
    for j in range(parameter3):
        for i in range(random.randint(3,5)):
            ready_exesizes += str(rnd(parameter2))
            ready_exesizes += random.choice(counting_simvols)
        ready_exesizes += str(rnd(parameter2))
        ready_exesizes+='=   \n'
    return ready_exesizes

#Третий тип заданий(Сокращение многочленов)
def question3_generation(parameter2, parameter3):
    ready_exesizes = ""
    lb = int("1"+"0"*(int(parameter2)-1))
    hb = int("1"+"0"*(int(parameter2)))
    exercises3 = [ f"({random.randint(lb, hb)}x² - {random.randint(lb, hb)}x + {random.randint(lb, hb)}) + ({random.randint(lb, hb)}x² + {random.randint(lb, hb)}x - {random.randint(lb, hb)})",
               f"({random.randint(lb, hb)}a - {random.randint(lb, hb)}b + {random.randint(lb, hb)}) - ({random.randint(lb, hb)}a + {random.randint(lb, hb)}b - {random.randint(lb, hb)})", 
               f"{random.randint(lb, hb)}y({random.randint(lb, hb)}y - {random.randint(lb, hb)}) - {random.randint(lb, hb)}({random.randint(lb, hb)}y² - {random.randint(lb, hb)})", 
               f"({random.randint(lb, hb)}m + {random.randint(lb, hb)})(m - {random.randint(lb, hb)})", 
               f"{random.randint(lb, hb)}(x - {random.randint(lb, hb)}) - {random.randint(lb, hb)}({random.randint(lb, hb)}x + {random.randint(lb, hb)})", 
               f"({random.randint(lb, hb)}p² - {random.randint(lb, hb)}p + {random.randint(lb, hb)}) - ({random.randint(lb, hb)}p² - {random.randint(lb, hb)}p - {random.randint(lb, hb)})", 
               f"({random.randint(lb, hb)}x - {random.randint(lb, hb)})(x + {random.randint(lb, hb)})", f"{random.randint(lb, hb)}k(k - {random.randint(lb, hb)}) + {random.randint(lb, hb)}({random.randint(lb, hb)}k - {random.randint(lb, hb)})", 
               f"(a - {random.randint(lb, hb)})² + (a + {random.randint(lb, hb)})²", 
               f"({random.randint(lb, hb)}x² - {random.randint(lb, hb)}x + {random.randint(lb, hb)}) - {random.randint(lb, hb)}({random.randint(lb, hb)}x² - {random.randint(lb, hb)}x - {random.randint(lb, hb)})" ]
    for i in range(parameter3):
        ready_exesizes += random.choice(exercises3)+"\n"
    return ready_exesizes

#question3_generation(1, 2)    

