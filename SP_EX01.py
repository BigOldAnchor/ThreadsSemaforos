""" 
Exercício realizado com auxílio de IA. Explicação de lógica para que haja 2 semáforos,
1 para a equipe e 1 para o limite de pilotos é bem-vinda.
"""

import multiprocessing
import time
import random

pista = None
equipes_na_pista = None
lock_equipes = None

equipes = [
    "Red Bull",
    "Ferrari",
    "Mercedes",
    "McLaren",
    "Aston Martin",
    "Alpine",
    "Williams"
]

carros = [
    ("Red Bull", "Carro 1"),
    ("Red Bull", "Carro 2"),
    ("Ferrari", "Carro 1"),
    ("Ferrari", "Carro 2"),
    ("Mercedes", "Carro 1"),
    ("Mercedes", "Carro 2"),
    ("McLaren", "Carro 1"),
    ("McLaren", "Carro 2"),
    ("Aston Martin", "Carro 1"),
    ("Aston Martin", "Carro 2"),
    ("Alpine", "Carro 1"),
    ("Alpine", "Carro 2"),
    ("Williams", "Carro 1"),
    ("Williams", "Carro 2")
]

def init(p, e, l):
    global pista
    global equipes_na_pista
    global lock_equipes

    pista = p
    equipes_na_pista = e
    lock_equipes = l

def piloto(id):
    equipe, carro = carros[id]

    print(f"{equipe} - {carro} aguardando liberação da pista")

    entrou = False

    while not entrou:
        with lock_equipes:
            if equipe not in equipes_na_pista:
                equipes_na_pista.append(equipe)
                entrou = True

        if not entrou:
            time.sleep(0.5)

    with pista:
        print(f"{equipe} - {carro} entrou na pista")

        for volta in range(1, 4):
            tempo_volta = round(random.uniform(1.0, 5.0), 1)

            inicio = time.time()
            time.sleep(tempo_volta)
            fim = time.time()

            print(f"{equipe} - {carro} completou a volta {volta} em {round(fim - inicio, 3)} minutos")

        print(f"{equipe} - {carro} saiu da pista")

    with lock_equipes:
        equipes_na_pista.remove(equipe)

def main():
    params = [i for i in range(14)]

    with multiprocessing.Manager() as manager:
        semaforo_pista = manager.Semaphore(5)
        equipes_ativas = manager.list()
        lock = manager.Lock()

        with multiprocessing.Pool(
            processes=14,
            initializer=init,
            initargs=(semaforo_pista, equipes_ativas, lock)
        ) as pool:
            pool.map(piloto, params)

if __name__ == "__main__":
    main()

