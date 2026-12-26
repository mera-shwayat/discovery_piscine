import sys
import time

try:
    Season = sys.argv[1]
except IndexError:
    print("Error: please provide a season.")
    sys.exit(1)

seasons = { "spring": (15, 6),
           "summer": (27, 7),
           "autumn": (19, 6),
           "winter": (8, 4)
           }
if Season not in seasons:
    print("Error: unknown season\nChoose spring, summer, autumn or winter")
    sys.exit(1)
average, variation = seasons[Season]
temperature = average - variation
step = variation * 2 / 24
counter = 0
try:
    while True:
        print(round(temperature, 2), flush=True)
        time.sleep(1)

        if counter < 24:
            temperature += step
        else:
            temperature -= step

        counter += 1
        if counter == 48:
            counter = 0
except KeyboardInterrupt:
    sys.exit(0)