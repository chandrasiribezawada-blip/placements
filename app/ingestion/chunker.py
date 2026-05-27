def create_chunks(companies):
    chunks = []

    for company in companies:
        text = f"""
        Company: {company['company']}
        Minimum CGPA: {company['cgpa']}
        Max Backlogs: {company['backlogs']}
        Package: {company['package']} LPA
        Bond: {company['bond']} years
        Topics: {company['topics']}
        Tech Focus: {company['tech_focus']}
        """

        chunks.append({
            "text": text,
            "metadata": {
                "company": company["company"],
                "section": "eligibility"
            }
        })

    return chunks