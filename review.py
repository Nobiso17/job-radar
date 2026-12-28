"""Ask a model for a closer look at the top matches. One request per job, saved so it's never repeated."""
import os, sys, time
from openai import OpenAI
from radar import db, ranked

PROMPT = """Compare this resume with this job posting. Use only facts in the resume.
Reply in under 150 words:
Verdict: apply / stretch / skip, with one reason
Hard requirements not met: (degree, years, visa, clearance, skills)
Resume bullets to lead with: (copy up to 2)

RESUME:
{resume}

JOB:
{job}"""

if __name__ == "__main__":
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    resume = open("resume.txt").read()
    client = OpenAI(base_url="https://openrouter.ai/api/v1",
                    api_key=os.environ["OPENROUTER_API_KEY"], max_retries=5)
    con = db()
    todo = [j for j in ranked(con) if not j["review"] and j["status"] == "new"][:limit]
    for j in todo:
        msg = client.chat.completions.create(
            model=os.getenv("OPENROUTER_MODEL", "openrouter/free"), max_tokens=4000,
            messages=[{"role": "user", "content": PROMPT.format(resume=resume, job=j["text"][:12000])}])
        answer = msg.choices[0].message.content if msg.choices else None
        if answer:
            con.execute("UPDATE jobs SET review=? WHERE url=?", (answer, j["url"]))
            con.commit()
            print("reviewed:", j["company"], "-", j["title"])
        time.sleep(3)
