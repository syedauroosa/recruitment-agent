candidates = ["Emma", "Sophia", "Joan"]
print(candidates)

candidate = {"name" : "Emma", "skills" : ["Python", "SQL"], "years": 3}
print(candidate["name"], candidate["skills"])

for name in candidates:
    print(name)
all_candidates=[
    {"name": "Emma", "skills":["Python","SQL"]},
    {"name": "Sophia", "skills":["Java","AWS"]},
    {"name": "Joan", "skills":["Artificial Intelligence", "Machine learning"]},
]
def find_by_skill(skill):
    for person in all_candidates:
        if skill in person["skills"]:
            print(person["name"])
find_by_skill("Python")

job_skills = ["Python", "SQL", "Java"]

def score_candidate(person):
    score = 0
    for skill in job_skills:
        if skill in person ["skills"]:
            score += 1
    return score
print(score_candidate(all_candidates[0]))

for person in all_candidates:
    print(person["name"],score_candidate(person))

all_candidates.append({"name": "Liam", "skills": ["Python","Java"], "years":2})
ranked = sorted(all_candidates, key = score_candidate, reverse = True)
for person in ranked:
    print(person["name"], score_candidate(person))


def explain_candidate(person):
    matched =[]
    missing = []
    for skill in job_skills:
        if skill in person ["skills"]:
            matched.append(skill)
        else:
            missing.append(skill)
    print(person["name"],"-", len(matched),"/", len(job_skills),":has",matched, ";missing", missing) 
for person in ranked:
    explain_candidate(person)

question_bank = {
    "Python": [
    "question 1 difference between list,tuple,set,dict?",
    "question 2 what are *args and **kwargs?",
    "question 3 difference between is and ==?",
    ],
    "SQL":[
    "question 4 Difference between SQL, MYSQL and PostgreSQL?",
    "question 5  how do you join two tables in SQL?",
    "question 6 what are the window function of SQL?",
    ],
    "Java":[
        "question 7 what is the difference bewteen Java and Python?",
        "what is OOP in Java?",
        "what is JVM?",
    ],
    # "Missing":[
    #     "how do you learn Java and what you build first?"
    #     "how do you learn Python and what you build first?"
    #     "how do you learn SQL and what you build first?"
    # ],
}

def interview_questions(person):
    questions =[]
    for skill in job_skills:
        if skill in person ["skills"]:
            questions.extend(question_bank[skill][:2])
        else:
            questions.append(f"How would you learn {skill} and what you build first with it?")
    while len(questions) < 5:
        questions.append("Tell me about a project you built and what you learned from it?")
    return questions[:5]

for person in ranked:
    print(person["name"],"interview question:")
    for question in interview_questions(person):
        print("-", question)