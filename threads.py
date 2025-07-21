import threading
from time import sleep, perf_counter


def do():
    print('Thread started')
    sleep(1)
    print('Thread finished')
    return

start = perf_counter()

threads = []

for _ in range(10):
    t = threading.Thread(target=do, daemon=True)
    t.start()
    threads.append(t)

# for t in threads:
#     t.join()

finish = perf_counter()

print(f'Finished in {round(finish-start, 2)} second(s)')

