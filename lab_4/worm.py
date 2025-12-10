import random
import time

network_size = 20
infected = [False] * network_size
infected[0] = True  

attempts_per_host = 6  # how much machines each infected host tries to infect each step

def spread(infected):
    new_state = infected.copy()
    for i, status in enumerate(infected):
        if status:
            for _ in range(attempts_per_host):
                target = random.randint(0, network_size - 1)
                new_state[target] = True
    return new_state

step = 0
while not all(infected):
    step += 1
    infected = spread(infected)
    print(f"Step {step}: {infected.count(True)} infected")
    time.sleep(0.2)

print("theyre all infected.")
