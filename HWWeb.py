import time
import threading

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def find_primes_single_thread(start, end):
    primes = []
    for num in range(start, end + 1):
        if is_prime(num):
            primes.append(num)
    return primes

def find_primes_multi_thread(start, end):
    mid = (start + end) // 2
    primes1, primes2 = [], []

    def worker(s, e, result_list):
        for num in range(s, e + 1):
            if is_prime(num):
                result_list.append(num)

    t1 = threading.Thread(target=worker, args=(start, mid, primes1))
    t2 = threading.Thread(target=worker, args=(mid + 1, end, primes2))

    t1.start()
    t2.start()
    t1.join()
    t2.join()

    return primes1 + primes2

def test_functions():
    print("Testing correctness...")
    res1 = find_primes_single_thread(1, 100)
    res2 = find_primes_multi_thread(1, 100)
    print("Results are equal:", res1 == res2)

def measure_time():
    ranges = [1000, 25000, 500000]

    for r in ranges:
        print(f"\nRange: 1 - {r}")

        start = time.time()
        find_primes_single_thread(1, r)
        end = time.time()
        print("Single thread time:", end - start, "seconds")

        start = time.time()
        find_primes_multi_thread(1, r)
        end = time.time()
        print("Multi thread time:", end - start, "seconds")

if __name__ == "__main__":
    test_functions()
    measure_time()

#Спостерігається, що на малих діапазонах(напр. 1000) однопоточний варіант завжди виявляється трохи швидшим.
#При збільшенні діапазону(напр. до 25 000) результати вирівнюються і мультипоточний варіант може інколи опинитися швидшим.
#Тоді як при ще більшому діапазоні(напр. 5 000 000) багатопоточний найчастіше виграє – це стається через те, що частина обчислень проводиться паралельно