import string
import time

def brute_force_simulation(password, max_len=3):
    chars = string.ascii_lowercase
    start_time = time.time()
    attempts = 0

    for length in range(1, max_len + 1):
        for c in chars:
            attempts += 1
            guess = c

            if guess == password:
                time_taken = round(time.time() - start_time, 2)
                return True, attempts, time_taken

    return False, attempts, None
