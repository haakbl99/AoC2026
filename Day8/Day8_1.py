import os
import time
def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')



def load_data(filename):
    data  = []
    with open(filename) as f:
        for line in f:
            data.append(line.strip().split(" ")[-1])
    return data[0], int(data[1]), int(data[2])
if __name__ == '__main__':

    verbose = True
    seed, start, pass_len = load_data("data.txt")
    start = start + 100000000000000
    # pass_len = int(pass_len)
    step = 0
    # idx = step-1
    ct = time.time()
    while len(seed) < (start + pass_len):
        step += 1
        to_add = seed[step - 1:2 * step - 1]
        to_add = to_add[::-1]
        seed += to_add
        if step % 1000 == 0:
            dt = time.time() - ct
            ct = time.time()
            print(step, dt)

    print(seed[start - 1:start + pass_len - 1])

    # ktwbdknvwtcdktwb
    # vwbkdctnvdknvwbd