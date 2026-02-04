
def cpu_work(seed):
    total = 0
    for i in range(10_000_00):
        total += (i * seed) % 97
    return total
