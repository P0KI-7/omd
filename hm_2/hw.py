import csv
from collections import defaultdict


INPUT_FILE = 'Corp_Summary.csv'
OUTPUT_FILE = 'report.csv'


def read_file(path):
    with open(path, "r", encoding='utf-8') as f:
        reader = csv.reader(f, delimiter=';')
        return list(reader)


def report_hierarchy(rows):
    data = rows[1:]
    deps_com = defaultdict(set)
    for s in data:
        deps_com[s[1]].add(s[2])

    for i, dep in enumerate(sorted(deps_com), start=1):
        print(f'{i}. {dep}: ')
        for j, team in enumerate(sorted(deps_com[dep]), start=1):
            print(f'{j}) {team}')
        print()


def get_department_stats(rows):

    salaries_by_department = defaultdict(list)
    for row in rows[1:]:
        department = row[1]
        salary = int(row[5])
        salaries_by_department[department].append(salary)

    stats = []
    for department in sorted(salaries_by_department):
        salaries = salaries_by_department[department]
        count = len(salaries)
        stats.append(
            {
                "department": department,
                "people": count,
                "min": min(salaries),
                "max": max(salaries),
                "avg": sum(salaries) / count,
            }
        )

    return stats


def report_summary(rows):

    stats = get_department_stats(rows)
    for i, stat in enumerate(stats, start=1):
        print(
            f"{i}. {stat['department']}:\n"
            f"1) people = {stat['people']}\n"
            f"2) min = {stat['min']}\n"
            f"3) max = {stat['max']}\n"
            f"4) avg = {stat['avg']:.2f}\n\n"
        )


def report_summary_csv(rows):
    stats = get_department_stats(rows)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as file:

        writer = csv.writer(file, delimiter=";")
        writer.writerow(
            ["Департамент", "people", "min", "max", "avg"]
        )

        for stat in stats:
            writer.writerow(
                [
                    stat["department"],
                    stat["people"],
                    stat["min"],
                    stat["max"],
                    round(stat["avg"], 2),
                ]
            )

    print(f"Done, recorded in {OUTPUT_FILE}")


def main(variant):
    rows = read_file(INPUT_FILE)
    if variant == 1:
        report_hierarchy(rows)
    elif variant == 2:
        report_summary(rows)
    elif variant == 3:
        report_summary_csv(rows)
    else:
        print('')


if __name__ == '__main__':
    for i in range(1, 4):
        main(i)
