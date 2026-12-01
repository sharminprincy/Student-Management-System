# ==========================================
# PROJECT: STUDENT MANAGEMENT SYSTEM
# Concepts: List, Tuple, Set, Dictionary, Function
# ==========================================

# LIST: Store multiple student records
students_dic = [
    {
        "id": "S101",
        "name": "Rahim",
        "age": 21,
        "department": "CSE",
        "marks": 85,
        "home district":"BBaria"
    },
    {
        "id": "S102",
        "name": "Nadia",
        "age": 22,
        "department": "EEE",
        "marks": 92,
        "home district":"Khustia"
    },
    {
        "id": "S103",
        "name": "Karim",
        "age": 21,
        "department": "CSE",
        "marks": 88,
        "home district":"Dhaka"
    },
    {
        "id": "S104",
        "name": "Sadia",
        "age": 21,
        "department": "ME",
        "marks": 91,
        "home district":"Chittagong"
    },
    {
        "id": "S105",
        "name": "Safia",
        "age": 23,
        "department": "CE",
        "marks": 77,
        "home district":"Rajshahi"
    }
]

# Fixed message for missing data
DEFAULT_MESSAGE = "Missing Data,Re-Entry Please"

# FUNCTION: Find student by ID
def find_student(student_id):
    for student in students_dic:
        if student["id"].lower() == student_id.lower():
            return student

    return None

# FUNCTION + TUPLE: Return fixed identity information
def get_student_identity(student):
    return (student["id"], student["name"])