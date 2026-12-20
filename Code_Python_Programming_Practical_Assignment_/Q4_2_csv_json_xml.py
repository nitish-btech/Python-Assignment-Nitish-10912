# Name: Nitish Kumar
# Roll Number: 10912
# Unit: 4
# Question Number: 4.2

import csv
import json
import os
import xml.etree.ElementTree as ET
from xml.dom import minidom

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

RAW_CSV = os.path.join(BASE_DIR, "employees_raw.csv")
CLEAN_CSV = os.path.join(BASE_DIR, "employees_clean.csv")
JSON_FILE = os.path.join(BASE_DIR, "employees.json")
XML_FILE = os.path.join(BASE_DIR, "employees.xml")
REJECTED_CSV = os.path.join(BASE_DIR, "rejected_records.csv")
REPORT_FILE = os.path.join(BASE_DIR, "etl_report.txt")

FIELDS = ["emp_id", "name", "department", "age", "salary", "city"]

VALID_DEPARTMENTS = {
    "CSE", "AIML", "ECE", "HR", "FINANCE"
}

SAMPLE_ROWS = [
    ["E001", " aarav sharma ", "cse", "28", "55000", "Delhi"],
    ["E002", "DIYA VERMA", "AIML", "31", "72000", "mumbai"],
    ["E003", "Rohan Das", "ece", "45", "68000", "Kolkata"],
    ["E004", "Sneha Iyer", "HR", "26", "41000", "Chennai"],
    ["E005", "Kabir Singh", "Finance", "39", "83000", "Pune"],
    ["E006", "Meera Nair", "AIML", "abc", "60000", "Kochi"],
    ["E007", "", "CSE", "33", "58000", "Jaipur"],
    ["E008", "Vikram Rao", "Marketing", "29", "47000", "Hyderabad"],
    ["E009", "Anjali Gupta", "CSE", "24", "-5000", "Lucknow"],
    ["E010", "Imran Khan", "ECE", "52", "91000", "Bhopal"],
    ["E003", "Rohan Das", "ece", "45", "68000", "Kolkata"],
    ["E011", "Pooja Mishra", "aiml", "35", "76500.50", "Patna"],
    ["E012", "Arjun Reddy", "CSE", "130", "52000", "Bengaluru"],
    ["E013", "Nisha Kapoor", "Finance", "41", "64000", ""]
]


def create_sample_csv():
    with open(RAW_CSV, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(FIELDS)
        writer.writerows(SAMPLE_ROWS)

    print(f"Sample input created: {os.path.basename(RAW_CSV)}")


# EXTRACT

def extract(path):
    with open(path, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


# TRANSFORM

def validate_and_clean(row, seen_ids):
    emp_id = (row.get("emp_id") or "").strip().upper()
    name = " ".join((row.get("name") or "").split()).title()
    department = (row.get("department") or "").strip().upper()
    city = (row.get("city") or "").strip().title()

    if not emp_id:
        return None, "Missing employee id"

    if emp_id in seen_ids:
        return None, "Duplicate employee id"

    if not name:
        return None, "Missing name"

    if department not in VALID_DEPARTMENTS:
        return None, f"Unknown department '{department}'"

    if not city:
        return None, "Missing city"

    try:
        age = int(row.get("age", ""))
    except ValueError:
        return None, "Age is not a number"

    if not 18 <= age <= 65:
        return None, f"Age {age} out of range (18-65)"

    try:
        salary = float(row.get("salary", ""))
    except ValueError:
        return None, "Salary is not a number"

    if salary <= 0:
        return None, "Salary must be positive"

    return {
        "emp_id": emp_id,
        "name": name,
        "department": department,
        "age": age,
        "salary": round(salary, 2),
        "city": city
    }, None


def add_derived_fields(record):
    if record["salary"] >= 80000:
        bonus_percent = 15
    elif record["salary"] >= 60000:
        bonus_percent = 10
    else:
        bonus_percent = 5

    bonus = round(record["salary"] * bonus_percent / 100, 2)

    record["bonus"] = bonus
    record["total_pay"] = round(record["salary"] + bonus, 2)

    record["experience_level"] = (
        "Senior" if record["age"] >= 40
        else ("Mid" if record["age"] >= 30 else "Junior")
    )

    return record


def transform(rows):
    clean = []
    rejected = []
    seen_ids = set()

    for line_number, row in enumerate(rows, start=2):
        record, reason = validate_and_clean(row, seen_ids)

        if record is None:
            rejected.append({
                "line": line_number,
                "reason": reason,
                **row
            })
        else:
            seen_ids.add(record["emp_id"])
            clean.append(add_derived_fields(record))

    return clean, rejected


# LOAD

def save_csv(records, path):
    if not records:
        return

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(records[0].keys())
        )
        writer.writeheader()
        writer.writerows(records)


def save_json(records, path):
    with open(path, "w", encoding="utf-8") as file:
        json.dump({"employees": records}, file, indent=4)


def save_xml(records, path):
    root = ET.Element("employees")

    for record in records:
        employee = ET.SubElement(
            root, "employee", id=record["emp_id"]
        )

        for key, value in record.items():
            if key != "emp_id":
                ET.SubElement(employee, key).text = str(value)

    pretty = minidom.parseString(
        ET.tostring(root, encoding="unicode")
    ).toprettyxml(indent="    ")

    with open(path, "w", encoding="utf-8") as file:
        file.write(pretty)


def save_rejected(rejected, path):
    if not rejected:
        return

    fieldnames = ["line", "reason"] + FIELDS

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
            extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(rejected)


# VERIFY

def read_json(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)["employees"]


def read_xml(path):
    tree = ET.parse(path)
    records = []

    for employee in tree.getroot().findall("employee"):
        record = {"emp_id": employee.get("id")}

        for child in employee:
            record[child.tag] = child.text

        records.append(record)

    return records


def build_report(total, clean, rejected, json_count, xml_count):
    lines = [
        "=" * 55,
        "          ETL PIPELINE REPORT",
        "=" * 55,
        "Prepared by: Nitish Kumar (Roll No. 10912)",
        ""
    ]

    lines.append(f"Records read (EXTRACT)      : {total}")
    lines.append(f"Records cleaned (TRANSFORM) : {len(clean)}")
    lines.append(f"Records rejected            : {len(rejected)}")
    lines.append(f"Records in JSON (verified) : {json_count}")
    lines.append(f"Records in XML (verified) : {xml_count}")

    lines.append("")
    lines.append("Rejected records and reasons:")

    for item in rejected:
        lines.append(
            f" line {item['line']:>2}: {item['reason']} "
            f"(id={item.get('emp_id', '')})"
        )

    lines.append("")

    if clean:
        total_pay = sum(r["total_pay"] for r in clean)
        departments = {}

        for record in clean:
            departments.setdefault(
                record["department"], []
            ).append(record["salary"])

        lines.append("Department-wise average salary:")

        for dept, salaries in sorted(departments.items()):
            lines.append(
                f" {dept:<8} "
                f"{sum(salaries) / len(salaries):>10.2f} "
                f"({len(salaries)} employees)"
            )

        top = max(clean, key=lambda r: r["total_pay"])

        lines.append("")
        lines.append(
            f"Total payout (salary + bonus): Rs.{total_pay:.2f}"
        )
        lines.append(
            f"Highest paid: {top['name']} - Rs.{top['total_pay']:.2f}"
        )

    lines.append("=" * 55)

    return "\n".join(lines)


def main():
    print("=" * 50)
    print(" STRUCTURED DATA ETL PIPELINE (CSV / JSON / XML)")
    print(" Nitish Kumar | Roll No. 10912")
    print("=" * 50)

    if not os.path.exists(RAW_CSV):
        create_sample_csv()

    try:
        rows = extract(RAW_CSV)

    except (OSError, csv.Error) as error:
        print("Could not read input file:", error)
        return

    print(
        f"EXTRACT : {len(rows)} rows read from "
        f"{os.path.basename(RAW_CSV)}"
    )

    clean, rejected = transform(rows)

    print(
        f"TRANSFORM: {len(clean)} valid, "
        f"{len(rejected)} rejected"
    )

    try:
        save_csv(clean, CLEAN_CSV)
        save_json(clean, JSON_FILE)
        save_xml(clean, XML_FILE)
        save_rejected(rejected, REJECTED_CSV)

        print(
            "LOAD     : employees_clean.csv, employees.json, "
            "employees.xml, rejected_records.csv"
        )

        json_records = read_json(JSON_FILE)
        xml_records = read_xml(XML_FILE)

    except (OSError, json.JSONDecodeError, ET.ParseError) as error:
        print("File error:", error)
        return

    report = build_report(
        len(rows),
        clean,
        rejected,
        len(json_records),
        len(xml_records)
    )

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write(report + "\n")

    print("\n" + report)

    if len(json_records) == len(xml_records) == len(clean):
        print(
            "\nVERIFY    : JSON and XML both match the cleaned data. "
            "ETL successful!"
        )
    else:
        print("\nVERIFY    : Record counts do not match!")


if __name__ == "__main__":
    main()