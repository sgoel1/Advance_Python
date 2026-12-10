from multiprocessing import Process, Value

def increment(counter):
    for _ in range(100_000):
        with counter.get_lock():
            counter.value += 1      # read → add → write: not atomic

if __name__ == "__main__":
    counter = Value("i", 0)     # shared integer
    procs = [Process(target=increment, args=(counter,)) for _ in range(4)]
    for p in procs: p.start()
    for p in procs: p.join()
    print(counter.value)        # expected 400000, usually prints less
