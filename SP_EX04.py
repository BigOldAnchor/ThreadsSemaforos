"""
Não foi possível realizar esse exercício com os semáforos 'manuais'. Explicação de lógica é bem-vinda.  
"""

import multiprocessing
import random
import time

semaforo = None
semaforoEquipe = None

escuderias = [
    "Ferrari",
    "Mercedes",
    "McLaren",
    "Williams",
    "Aston-Martin",
    "Red Bull",
    "Sauber"
]

pilotos = ["1º Piloto", "2º Piloto"]


def init(sem, semEquipe):
    global semaforo, semaforoEquipe
    semaforo = sem
    semaforoEquipe = semEquipe


def sessaoTreino(equipe_id, piloto_id):
    semaforo.acquire()
    semaforoEquipe[equipe_id].acquire()
    try:
        pilotoSaiu(equipe_id, piloto_id)
        pilotoCorrendo(equipe_id, piloto_id)
    finally:
        semaforoEquipe[equipe_id].release()
        semaforo.release()

    pilotoTerminou(equipe_id, piloto_id)


def pilotoSaiu(equipe_id, piloto_id):
    print(f"{pilotos[piloto_id]} da {escuderias[equipe_id]} entrou na pista.")


def pilotoCorrendo(equipe_id, piloto_id):
    voltasCompletadas: int = 0

    while voltasCompletadas < 3:
        tempoVolta = round(random.uniform(1.0, 2.0), 2)

        time.sleep(tempoVolta)
        print(f"{pilotos[piloto_id]} da equipe ")
        print(f"{escuderias[equipe_id]}")
        print(f"{voltasCompletadas + 1}ª volta - ")
        print(*f"{tempoVolta} minutos")
            
        voltasCompletadas += 1


def pilotoTerminou(equipe_id, piloto_id):
    print(f"{pilotos[piloto_id]} da {escuderias[equipe_id]} voltou aos pits.")


def main():
    params = []

    for equipe_id in range(len(escuderias)):
        for piloto_id in range(len(pilotos)):
            params.append((equipe_id, piloto_id))

    with multiprocessing.Manager() as manager:
        sem = manager.Semaphore(5)
        semEquipe = [
            manager.Semaphore(1)
            for _ in range(len(escuderias))
        ]
        
        with multiprocessing.Pool(
            processes=14,
            initializer=init,
            initargs=(sem, semEquipe)
        ) as pool:
            pool.map(sessaoTreino, params)


if __name__ == "__main__":
    main()

