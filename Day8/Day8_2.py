from Day8_1 import load_data

seed, start, pass_len = load_data("data.txt")

start += 100000000000000
''''
seed = "abcde"
start = 60
pass_len = 8

n = 13000000
while True:
    thing = (n**2+n)/2
    print(thing)
    if thing > goal:
        print(n)
        break
    n +=1
'''
seed_len = len(seed)
seed = [0,1,2,3,4,5,6,7]
# 0
# 1,2
# 2,3,4
# 3,4,5,6
# 4,5,6,7,8
# 5,6,7,8,9,10
# ...
# 7,8,9,10,11,12,13,14,15
# 8,9,10,11,12,13,14,15,16
#b = [7,8,9,10,11,12,13,14,15]

step = 0
while  seed_len < (start + pass_len):
    step += 1
    to_add = seed[:step]
    to_add = to_add[::-1]
    seed += to_add
    seed_len += len(to_add)
    seed = seed[1:]
    print(to_add)
    if seed_len > 1000:
        break

print(seed[start-step-1:pass_len+start-step-1])
#summen av alle heltall fra 1 til 14 142 136
# det betyr at vi må kjøre algoritmen fra dag 8-1 14 142 136 ganger for å få svaret

