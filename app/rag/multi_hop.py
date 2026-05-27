companies = []

def best_company(cgpa, backlog):

    eligible = []

    for company in companies:

        if (
            float(company["cgpa"]) <= cgpa
            and
            int(company["backlogs"]) >= backlog
        ):

            eligible.append(company)

    if not eligible:
        return "No eligible companies found."

    best = max(
        eligible,
        key=lambda x: float(x["package"])
    )

    return best