import multiprocessing
import time
import random

posCheg: int = 0
semaforo = None

def init(chegada, sem):
    global posCheg, semaforo
    posCheg = chegada
    semaforo = sem

def sapo(id):
    global semaforo
    
    sapoSaltando(id)
    
    with semaforo:
        sapoChegada(id)    

def sapoSaltando(id):
    global posCheg
    pontoChegada: int = 0
    salto: int = 0
    tempo: float = 0.0
    distPercorrida: int = 0
    
    pontoChegada = random.randint(20,30)
    salto = random.randint(1,5)
    tempo = 0.1
    
    while distPercorrida <= pontoChegada:
        distPercorrida += salto
        time.sleep(tempo)
        
        print(f"Sapo {id+1} saltou {salto} cm e está a {pontoChegada - distPercorrida} da chegada.")
    print(f"Sapo {id+1} chegou na linha de chegada!")
    posCheg.value += 1
    
def sapoChegada(id):
    print(f"Sapo {id + 1} foi o {posCheg.value}o a chegar.")
    

def main():
    j: int = 0
    params: int = [0] * 5
    sem = None
    chegada: int = 0
    
    chegada = multiprocessing.Value('i', 0)

    for j in range(5):
        params[j] = j
        
    with multiprocessing.Manager() as manager:
        sem = manager.Semaphore(1)
        
        with multiprocessing.Pool(
            processes=4,
            initializer=init,
            initargs=(chegada, sem,)
        ) as pool:
            pool.map(sapo, params)

if __name__ == "__main__":
    main()