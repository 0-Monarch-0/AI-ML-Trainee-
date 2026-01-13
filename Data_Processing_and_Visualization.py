"""
Assumption:
I am using a mock api endpoint that returns student names and their test scores in json format.
"""

import requests
import matplotlib.pyplot as plt

api_url = "https://mocki.io/v1/959a4e32-8537-4fea-ba4b-f93062f7e920" 
#since i couldnt find a public api for student scores, i created a mock api using mocki.io,
#i hope that is acceptable.

def fetch_student_scores():
    print(f"fetching student data.")

    try:
        response = requests.get(api_url)
        response.raise_for_status()

        data = response.json()
        return data
    
    except requests.exceptions.RequestException as e:
        print(f"Error while fetching data: {e}")
        return []

def calculate_average_score(students):
    if not students:
        return 0

    total_score  = 0

    for student in students:
        total_score += student.get("score",0)
    
    avg_score = total_score / len(students)
    return avg_score

def plot_students_scores(students):
    if not students:
        print("no data to plot")
        return

    names = []
    scores = []

    for student in students:
        names.append(student.get("name","unknown"))
        scores.append(student.get("score",0))
    
    plt.bar(names,scores)
    plt.xlabel("students")
    plt.ylabel("scores")
    plt.title("students test scores")

    plt.show()
    

#main
if __name__ == "__main__":
    
    students_data = fetch_student_scores()

    if students_data:
        avg_score = calculate_average_score(students_data)
        print(f"avg score of students: {avg_score}")

        plot_students_scores(students_data)
    
    else:
        print("No student data received.")