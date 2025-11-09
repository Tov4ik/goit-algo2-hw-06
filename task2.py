import time 
import json
from datasketch import HyperLogLog

#    !!!Файл lms-stage-access.log потрібно помістити в теку goit-algo2-hw-06 ДО запуску скрипта!!!

LOG_FILE = 'lms-stage-access.log'

def extract_ips(logfile):
    """
    (Критерій 1)
    Читає JSON-лог-файл рядок за рядком, витягує IP з поля
    "remote_addr" та ігнорує пошкоджені рядки.
    """
    
    print(f"Починаю обробку файлу: {logfile}...\n")
    try:
        with open(logfile, 'r') as f:
            for line in f:
                try:
                    data = json.loads(line)

                    ip = data.get("remote_addr")
                    
                    if ip:
                        yield ip
                        
                except json.JSONDecodeError:
                    pass 
                
    except FileNotFoundError:
        print(f"ПОМИЛКА: Файл '{logfile}' не знайдено.")
        print("Переконайтеся, що файл знаходиться в тій самій теці, що й task2.py")
        yield from [] 

def exact_count(ip_generator):
    """
    (Критерій 2)
    Рахує точну кількість унікальних IP-адрес за допомогою 'set'.
    """
    unique_ips = set()
    for ip in ip_generator:
        unique_ips.add(ip)
    return len(unique_ips)

def hll_count(ip_generator):
    """
    (Критерій 3)
    Рахує наближену кількість унікальних IP-адрес за 
    допомогою HyperLogLog.
    """
    hll = HyperLogLog(p=14)
    for ip in ip_generator:
        ip_bytes = ip.encode('utf-8')
        hll.update(ip_bytes)
    return hll.count()

if __name__ == "__main__":
    
    results = {} 
    
    print("Запускаю точний підрахунок (set)...")
    start_time_exact = time.time()
    
    ip_gen_exact = extract_ips(LOG_FILE)
    count_exact = exact_count(ip_gen_exact)
    
    end_time_exact = time.time()
    time_exact = end_time_exact - start_time_exact
    
    results['exact_count'] = count_exact
    results['exact_time'] = time_exact
    
    if count_exact == 0:
        print("\n!!! УВАГА: Точний підрахунок повернув 0. "
              "Схоже, IP-адреси не були знайдені. !!!\n")
    else:
        print(f"Точний підрахунок завершено за {time_exact:.4f} сек.\n")

    print("Запускаю наближений підрахунок (HyperLogLog)...")
    start_time_hll = time.time()
    
    ip_gen_hll = extract_ips(LOG_FILE)
    count_hll = hll_count(ip_gen_hll)
    
    end_time_hll = time.time()
    time_hll = end_time_hll - start_time_hll
    
    results['hll_count'] = count_hll
    results['hll_time'] = time_hll
    
    print(f"HLL підрахунок завершено за {time_hll:.4f} сек.\n")

    # Виведення результатів (Критерій 4) 
    
    print("-" * 65)
    print("Результати порівняння:")
    print(f"{'Метрика':<25} | {'Точний підрахунок (set)':<20} | {'HyperLogLog':<20}")
    print("-" * 65)
    print(f"{'Унікальні елементи':<25} | {results['exact_count']:<20.0f} | {results['hll_count']:<20.0f}")
    print(f"{'Час виконання (сек.)':<25} | {results['exact_time']:<20.4f} | {results['hll_time']:<20.4f}")
    print("-" * 65)
    
    # Розрахунок похибки
    error = abs(results['exact_count'] - results['hll_count'])
    
    if results['exact_count'] > 0:
        error_percent = (error / results['exact_count']) * 100
    else:
        error_percent = 0.0 
    
    print(f"\nТочна кількість: {results['exact_count']}")
    print(f"Оцінка HLL:    {int(results['hll_count'])}")
    print(f"Абсолютна похибка: {int(error)} елементів")
    print(f"Відносна похибка: {error_percent:.3f}%")