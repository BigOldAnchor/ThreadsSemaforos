import multiprocessing
import random
import time

posCheg: int = 0
posPassagem: int = 0
semaforo = None

def init(chegada, passagem, sem):
    global posCheg, posPassagem, semaforo
    
    posCheg = chegada
    posPassagem = passagem
    semaforo = sem

def pessoa(id):
    global semaforo
    
    pessoaCaminhando(id)
    
    with semaforo:
        pessoaPassando(id)
    
    pessoaCruzou(id)

def pessoaCaminhando(id):
    global posCheg
    pontoPorta : int = 0
    
    pontoPorta = random.randint(40,60)
    deslocamento = random.randint(4,6)
    tempo = 1
    distPercorrida = 0
    
    while distPercorrida <= pontoPorta:
        distPercorrida += deslocamento
        time.sleep(tempo)
        
        print(f"Pessoa {id+1} caminhou {deslocamento} metros e está a {pontoPorta - distPercorrida} metros da porta.")
    
    posCheg.value += 1 
    print(f"Pessoa {id+1} foi a {posCheg.value}a a chegar.")

def pessoaPassando(id):
    print(f"Pessoa {id+1} está passando pela porta...")
    tempoCruzando = random.randint(1,2)
    time.sleep(tempoCruzando)

def pessoaCruzou(id):
    global posPassagem
    posPassagem.value += 1
    print(f"Pessoa {id+1} cruzou pela porta e foi a {posPassagem.value}a a sair.")

def main():
    j: int = 0
    params: int = [0] * 4
    chegada: int = 0
    passagem : int = 0
    sem = None
    
    chegada = multiprocessing.Value('i', 0)
    passagem = multiprocessing.Value('i', 0)
    
    for j in range(4):
        params[j] = j
    
    with multiprocessing.Manager() as manager:
        sem = manager.Semaphore(1)

        with multiprocessing.Pool(
            processes=4,
            initializer=init,
            initargs=(chegada, passagem, sem)
        ) as pool:
            pool.map(pessoa, params)

if __name__ == "__main__":
    main()