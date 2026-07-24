import csv
import os
import sys


def load_csv_data():
    """
    Prompts the user to enter the filename, checks if it exists,
    and extracts all fields into a list of dictionaries.
    """
    filename = input("Enter the name of the CSV file to process (e.g., grades.csv): ")

    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' was not found.")
        sys.exit(1)

    assignments = []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                assignments.append({
                    "assignment": row["assignment"],
                    "group": row["group"],
                    "score": float(row["score"]),
                    "weight": float(row["weight"])
                })

        return assignments

    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        sys.exit(1)


def evaluate_grades(data):
    print("\n--- Processing Grades ---")

    formative = summative = 0
    form_weight = sum_weight = total_weight = 0
    failed = []

    for item in data:
        score = item["score"]
        weight = item["weight"]

        # Check score
        if score < 0 or score > 100:
            print("Error: Scores must be between 0 and 100.")
            return

        total_weight += weight

        if item["group"] == "Formative":
            formative += score * weight / 100
            form_weight += weight

            if score < 50:
                failed.append(item)

        else:
            summative += score * weight / 100
            sum_weight += weight

    # Check weights
    if total_weight != 100 or form_weight != 60 or sum_weight != 40:
        print("Error: Invalid assignment weights.")
        return

    final_grade = formative + summative
    gpa = final_grade * 5 / 100

    print(f"Final Grade: {final_grade:.2f}%")
    print(f"GPA: {gpa:.2f}")

    if (formative / form_weight * 100) >= 50 and (summative / sum_weight * 100) >= 50:
        print("Final Decision: PASSED")
    else:
        print("Final Decision: FAILED")

    if failed:
        highest = failed[0]["weight"]

        for item in failed:
            if item["weight"] > highest:
                highest = item["weight"]

        print("\nResubmission:")
        for item in failed:
            if item["weight"] == highest:
                print("-", item["assignment"])


if __name__ == "__main__":
    course_data = load_csv_data()
    evaluate_grades(course_data)