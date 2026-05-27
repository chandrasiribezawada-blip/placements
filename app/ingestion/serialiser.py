def serialize_company(row):
    return {
        "company": row[0],
        "cgpa": row[1],
        "backlogs": row[2],
        "package": row[3],
        "bond": row[4],
        "topics": row[5],
        "tech_focus": row[6]
    }