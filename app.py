import asyncio
from agents import Agent, Runner, function_tool


@function_tool
def read_resume() -> str:
    """Read candidate resume details."""
    with open("resume.txt", "r", encoding="utf-8") as file:
        return file.read()


@function_tool
def read_job_description() -> str:
    """Read job description details."""
    with open("jd.txt", "r", encoding="utf-8") as file:
        return file.read()


@function_tool
def find_missing_keywords(resume: str, jd: str) -> str:
    """Find important JD keywords missing from resume."""
    important_keywords = [
        "python",
        "fastapi",
        "rest api",
        "postgresql",
        "mysql",
        "docker",
        "kubernetes",
        "linux",
        "git",
        "jenkins",
        "ci/cd",
        "microservices",
        "unit testing",
        "pytest",
        "debugging",
        "production support"
    ]

    resume_lower = resume.lower()
    jd_lower = jd.lower()

    missing = []

    for keyword in important_keywords:
        if keyword in jd_lower and keyword not in resume_lower:
            missing.append(keyword)

    if not missing:
        return "No major important keywords are missing."

    return "Missing keywords: " + ", ".join(missing)

@function_tool
def calculate_ats_score(resume: str, jd: str) -> str:
    """Calculate a simple ATS score based on keyword match."""
    important_keywords = [
        "python",
        "fastapi",
        "rest api",
        "postgresql",
        "mysql",
        "docker",
        "kubernetes",
        "linux",
        "git",
        "jenkins",
        "ci/cd",
        "microservices",
        "unit testing",
        "pytest",
        "debugging",
        "production support"
    ]

    resume_lower = resume.lower()
    jd_lower = jd.lower()

    jd_keywords = []
    matched_keywords = []
    missing_keywords = []

    for keyword in important_keywords:
        if keyword in jd_lower:
            jd_keywords.append(keyword)

            if keyword in resume_lower:
                matched_keywords.append(keyword)
            else:
                missing_keywords.append(keyword)

    if not jd_keywords:
        return "ATS score cannot be calculated because no known keywords were found in JD."

    score = int((len(matched_keywords) / len(jd_keywords)) * 100)

    return f"""
    ATS Score: {score}/100

    Matched keywords:
    {", ".join(matched_keywords)}

    Missing keywords:
    {", ".join(missing_keywords)}
    """

@function_tool
def read_memory() -> str:
    """Read saved candidate memory."""
    with open("memory.json", "r", encoding="utf-8") as file:
        return file.read()

agent = Agent(
    name="Job Interview Preparation Agent",
   instructions="""
You are a job interview preparation agent for Nayan Bora.

First read memory.
Then read resume.
Then read job description.
Then prepare output based on real experience.

Do not invent fake experience.
Use simple English.
Use interview-ready wording.
""",
    tools=[
    read_memory,
    read_resume,
    read_job_description,
    find_missing_keywords,
    calculate_ats_score
],
)


async def main():
    user_task = """
    Analyze my resume against the job description.
    Give ATS score, missing keywords, improvement points,
    interview questions, and a 60 second self introduction.
    """

    result = await Runner.run(agent, user_task)
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())