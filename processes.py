import multiprocessing
from time import sleep, perf_counter


def do():
    sleep(1)
    return

start = perf_counter()

threads = []

for _ in range(10):
    t = multiprocessing.Process(target=do)
    t.start()
    threads.append(t)

for t in threads:
    t.join()

finish = perf_counter()

print(f'Finished in {round(finish-start, 2)} second(s)')

