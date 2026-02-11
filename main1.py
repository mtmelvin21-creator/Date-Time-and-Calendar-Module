import random
import time

def get_random_date():
    year = random.randint(2010 , 2026)
    month = random.randint(1 , 12)
    day = random.randint(1 , 28)

    timestamp = int(time.time())

    print("Random date: ", day , "/", month , "/", year)
    print("Timestamp: ", timestamp)

get_random_date()