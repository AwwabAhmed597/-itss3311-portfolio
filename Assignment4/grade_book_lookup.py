grade_book_lookup.py

# FILE HEADER 
# ========================================================= 
# ITSS 3311 - Assignment 4: Student Grade Book Lookup 
# Student Name: Awwab Ahmed 
# Date: 9-21-2026 
# File: grade_book_lookup.py 
# 
# Description: 
# Looks up a student in a grade book dictionary. If found, 
# reports stats. If not found, offers to add the student. 
# Uses: dictionaries, lists, sum(), len(), max(), sorted() 
# ========================================================= 
 
 
grade_book = { 
    "Awwab": [84, 92, 89], 
    "Ahmed": [85, 97, 71] 
} 
 
name = input("Enter a student's name: ") 
 
if name in grade_book: 
    scores = grade_book[name] 
 
else: 
    print(f"{name} is not in the grade book.") 
    answer = input(f"Would you like to add {name}? Enter Y or N: ") 
 
    if answer.upper() == "Y": 
        score_text = input(f"Enter {name}'s scores, separated by commas: ") 
 
     
        scores = [int(score) for score in score_text.split(",")] 
 
     
        grade_book[name] = scores 
 
        print(f"{name} added!") 
 
    else: 
        scores = None 
        if scores is not None: 
    print(f"{name}: {scores}") 
 
    average = sum(scores) / len(scores) 
    print(f"Average: {average:.2f}") 
 
    highest = max(scores) 
    print(f"Highest: {highest}") 
 
    above_average = 0 
 
    for score in scores: 
        if score > average: 
            above_average += 1 
 
    print(f"Scores above average: {above_average}") 
 
    sorted_scores = sorted(scores, reverse=True) 
 
    print(f"Sorted (highest to lowest): {sorted_scores}") 
