from dataclasses import dataclass

DELIMITER = ";"


@dataclass
class Timestamp:
    weekday: str
    hour: str
    consumption: float
    price: float


@dataclass
class DayUsage:
    weekday: str
    usage: float = 0.0
    cost: float = 0.0


def read_file(filename):
    timestamps = []

    with open(filename, "r") as file:
        for line in file:
            if line.strip() == "":
                continue

            columns = line.rstrip().split(DELIMITER)

            timestamp = Timestamp(
                columns[0],
                columns[1],
                float(columns[2]),
                float(columns[3])
            )

            timestamps.append(timestamp)

    return timestamps


def analyse_timestamps(timestamps):
    weekdays = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]

    results = []

    for day in weekdays:
        usage = 0.0
        cost = 0.0

        for timestamp in timestamps:
            if timestamp.weekday == day:
                usage += timestamp.consumption
                cost += timestamp.consumption * timestamp.price

        results.append(DayUsage(day, usage, cost))

    return results


def display_results(results):
    print("Displaying results.")
    print("### Electricity consumption summary ###")

    for day in results:
        print(
            f" - {day.weekday} usage {day.usage:.2f} kWh, "
            f"cost {day.cost:.2f} €"
        )

    print("### Electricity consumption summary ###")


def main():
    print("Program starting.")

    filename = input("Insert filename: ")

    print(f'Reading file "{filename}".')

    timestamps = read_file(filename)

    print("Analysing timestamps.")

    results = analyse_timestamps(timestamps)

    display_results(results)

    print("Program ending.")


main()