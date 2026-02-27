def generate_explanation(student_skills, project_skills):
    student_set = set(student_skills.lower().split(','))
    project_set = set(project_skills.lower().split(','))
    matched = student_set.intersection(project_set)

    if not matched:
        return "No strong skill match found"

    return f"Matched Skills: {', '.join(matched)}"