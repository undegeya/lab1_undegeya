# lab1_undegeya
# Grade Evaluator & Archiver

## Files

- grade-evaluator.py: Is python program file that will take inputed csv filename, reads it, and checks if it exists and checks if formative weight is 60% and summative weight is 40%. load_csv_data() ask the user for the filename,check if it exists,open it,read every row,convert scores into numbers and return a list.In evaluate_grades() is where almost the entire assignment is done.If user gives an empty CSV,there is nothing to calculate instead of crashing, print "Error: Invalid assignment weights". failed_formative = [] it will store every formative assignment below 50%.Then there is loop through every assignment and validating scores as assignment says that scores must be between 0-100 and validating weight formative holds 60% and summative holds 40%. Then i calculated GPA which is equal to GPA = (Total Grade / 100) × 5.0 and made decision of pass or fail through if formative_percentage >= 50 and summative_percentage >= 50:, this file is one that holds most of the logic of the assignment.

- organizer.sh: This starts with checing if folder archive exists if not creating it and created timestamp variable to ensure every backup gets a unique name. Then created new_name variable that will create grades_$timestamp.csv by moving the original grades CSV into the archive folder and renames it with the timestamp, then touched a new empty grades.csv, ready for the next batch of grades. After all, I added a new entry to organizer.log every time the script runs, creating a history of archived files.

- grades.csv: Is file I used to add a new entry to organizer.log every time the script runs, creating a history of archived files and for testing logic in grade-evaluator.py file to calculate GPA, final grade and final desicion.

## Run Python

python3 grade-evaluator.py

Enter:

grades.csv

## Run Shell Script

chmod +x organizer.sh
./organizer.sh