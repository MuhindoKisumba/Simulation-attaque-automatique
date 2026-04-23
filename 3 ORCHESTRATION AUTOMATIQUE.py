import time
from simulator import simulate_bruteforce, simulate_db_attack

while True:
    simulate_bruteforce()
    time.sleep(10)

    simulate_db_attack()
    time.sleep(15)
