import csv
import os

risks = []

with open("risks.csv", "r") as file:
    reader = csv.DictReader(file)
    for risk in reader:
        likelihood = int(risk['likelihood'])
        impact = int(risk["impact"])
        control_effectiveness = float(risk["control_effectiveness"])

        inherent = likelihood * impact
        residual = round(inherent* (1 - control_effectiveness), 1)

        if residual >= 15:
            rating = "Critical"
        elif residual >= 10:
            rating = "High"
        elif residual >= 5:
            rating = "Medium"
        else:
            rating = "Low"

        risk["inherent"] = inherent
        risk["residual"] = residual
        risk["rating"] = rating
        risks.append(risk)

risks = sorted(risks, key=lambda risk: risk["residual"], reverse=True)

counts = {
    "Critical": 0,
    "High": 0, 
    "Medium": 0, 
    "Low": 0, 
}

for risk in risks: 
    counts[risk["rating"]] += 1


print(counts)
print(sum(counts.values()))
#print(risks[0])
#for risk in risks:
    #print(f"{risk['id']} | Residual: {risk['residual']} | Rating: {risk['rating']}")

os.makedirs("output", exist_ok=True)

heatmap = [
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0]
]

for risk in risks: 
    likelihood = int(risk["likelihood"])
    impact = int(risk["impact"])

    heatmap[likelihood - 1][impact - 1] += 1
for row in heatmap:
    print(row)

total = 0
for row in heatmap:
    total += sum(row)
print(total)

assert sum(counts.values()) == len(risks)
assert total == len(risks)

print("Validation checks passed.")


with open("output/risk_report.md", "w") as report:
    report.write("# Executive Risk Report\n")
    report.write("\n")
    report.write("## Risk Summary\n")
    report.write(f"Total risks assessed: {len(risks)}\n")
   #report.write(f"- Critical: {counts['Critical']}\n")
    #report.write(f"- High: {counts['High']}\n")
    #report.write(f"- Medium: {counts['Low']}\n")

    for category in counts:
        report.write(f"- {category}: {counts[category]}\n")

    report.write("\n## Inherent Risk Heat Map\n\n")
    report.write("| Likelihood / Impact | 1 | 2 | 3 | 4 | 5 |\n")
    report.write("|---|---|---|---|---|---|\n")

    for level in range(5, 0, -1):
        row = heatmap[level - 1]
        report.write(f"| {level} |")

        for count in row:
            report.write(f" {count} |")

        report.write("\n")

    report.write("\n## Top 3 Residual Risks\n\n")
    report.write("| Risk | Asset | Residual | Rating | Owner |\n")
    report.write("|---|---|---|---|---|\n")

    for risk in risks[:3]:
        report.write(
            f"| {risk['id']} | {risk['asset']} | "
            f"{risk['residual']} | {risk['rating']} | "
            f"{risk['owner']} |\n"
        )


    report.write("\n## Executive Summary\n\n")
    report.write(f"A total of {len(risks)} risks were assessed. ")
    report.write(f"{counts['High']} risks are rated High and ")
    report.write(f"{counts['Critical']} are rated Critical.\n\n")

    report.write(
        "Management should prioritize reviewing High and "
        "Critical risks, validate control effectiveness, "
        "and establish appropriate risk treatment plans.\n"
    )

print("Risk report generated successfully!")