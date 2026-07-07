"""
A record keeper for student data. Covers the full lifecycle — create, read,
update, delete — plus a name/roll search. Everything is stored in students.json
so your records are still there next time you open the program.
"""
import json
from pathlib import Path

DB = Path(__file__).parent / "students.json"


def load():
    return json.loads(DB.read_text()) if DB.exists() else {}


def save(students):
    DB.write_text(json.dumps(students, indent=2))


def add(students):
    roll = input("Roll number: ").strip()
    if roll in students:
        print("A student with that roll number already exists.")
        return
    students[roll] = {
        "name": input("Name: ").strip(),
        "grade": input("Grade/Class: ").strip(),
        "email": input("Email: ").strip(),
        "marks": float(input("Marks (%): ") or 0),
    }
    save(students)
    print("✅ Student added.")


def list_all(students):
    if not students:
        print("No students yet.")
        return
    print(f"\n{'Roll':<8}{'Name':<20}{'Grade':<8}{'Marks':<8}Email")
    print("-" * 60)
    for roll, s in sorted(students.items()):
        print(f"{roll:<8}{s['name']:<20}{s['grade']:<8}{s['marks']:<8}{s['email']}")


def search(students):
    query = input("Search by name or roll: ").strip().lower()
    hits = {r: s for r, s in students.items()
            if query in r.lower() or query in s["name"].lower()}
    list_all(hits) if hits else print("No match found.")


def update(students):
    roll = input("Roll number to update: ").strip()
    if roll not in students:
        print("Not found.")
        return
    student = students[roll]
    for field in ("name", "grade", "email"):
        value = input(f"{field.title()} [{student[field]}]: ").strip()
        if value:
            student[field] = value
    marks = input(f"Marks [{student['marks']}]: ").strip()
    if marks:
        student["marks"] = float(marks)
    save(students)
    print("✅ Updated.")


def delete(students):
    roll = input("Roll number to delete: ").strip()
    if students.pop(roll, None):
        save(students)
        print("🗑 Deleted.")
    else:
        print("Not found.")


if __name__ == "__main__":
    students = load()
    actions = {"1": add, "2": list_all, "3": search, "4": update, "5": delete}
    while True:
        print("\n=== Student Management System ===")
        print("1) Add  2) List  3) Search  4) Update  5) Delete  6) Exit")
        choice = input("Choose: ").strip()
        if choice == "6":
            break
        action = actions.get(choice)
        if action:
            action(students)
