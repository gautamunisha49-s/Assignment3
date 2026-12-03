# Q11. Job posting parser
postings = [
    "Data Analyst | Kathmandu | 60000 | python, sql, excel",
    "  web developer|Pokhara|45000|html, css, javascript ",
    "ML Engineer | Lalitpur | 95000 | Python, Machine Learning, SQL"
]

my_skills = {"python", "sql", "html"}

# 1. Convert job postings into dictionaries
jobs = []

for post in postings:
    parts = post.split("|")
    title = parts[0].strip().title()
    city = parts[1].strip().title()
    salary = int(parts[2].strip())

    # Fix ML Engineer title
    title = title.replace("Ml", "ML")
    skills = parts[3].strip().lower().split(", ")
    job = {
        "title": title,
        "city": city,
        "salary": salary,
        "skills": skills
    }

    jobs.append(job)

# 2. Print each job and matching skills
for job in jobs:
    matches = 0
    for skill in job["skills"]:

        if skill in my_skills:
            matches += 1

    print(
        f"{job['title']:15} {job['city']:10} "
        f"NPR {job['salary']:7,} "
        f"match {matches}/{len(job['skills'])}"
    )

# 3. List jobs that need Python

python_jobs = []
for job in jobs:
    if "python" in job["skills"]:
        python_jobs.append(job["title"])
print("Jobs needing Python:", python_jobs)


# 4. Find highest salary job
highest_job = max(jobs, key=lambda x: x["salary"])
print("Highest salary:", highest_job["title"])

# 5. First title in capitals and count letters
first_title = jobs[0]["title"].upper()
letters = len(first_title.replace(" ", ""))
print(f"Title in capitals: {first_title} | letters: {letters}")
