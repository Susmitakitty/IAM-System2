import csv
import time
import random
import argparse
from datetime import datetime

filename = "asset_data.csv"

def collect_data(duration=None):

    fieldnames = [
        'timestamp',
        'asset_id',
        'temperature',
        'vibration'
    ]

    start_time = time.monotonic()

    try:
        with open(filename, 'a', newline='') as csvfile:

            writer = csv.DictWriter(
                csvfile,
                fieldnames=fieldnames
            )

            # Write header if file is empty
            if csvfile.tell() == 0:
                writer.writeheader()

            while duration is None or time.monotonic() - start_time < duration:

                data = {
                    'timestamp': datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    ),
                    'asset_id': f"Asset-{random.randint(1, 5)}",
                    'temperature': round(
                        random.uniform(20.0, 80.0), 2
                    ),
                    'vibration': round(
                        random.uniform(0.1, 5.0), 2
                    )
                }

                writer.writerow(data)
                csvfile.flush()

                print(f"Logged: {data}")

                time.sleep(10)

    except KeyboardInterrupt:
        print("Data collection stopped by user.")

if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    parser.add_argument("--duration", type=int, default=None)
    args = parser.parse_args()

    collect_data(args.duration)