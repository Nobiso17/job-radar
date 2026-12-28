import html, json, re, sqlite3, urllib.request
from config import *

def db():
    con = sqlite3.connect("jobs.db")
    con.row_factory = sqlite3.Row
    con.execute("""CREATE TABLE IF NOT EXISTS jobs (url TEXT PRIMARY KEY, company TEXT, title TEXT,
        location TEXT, text TEXT, open INTEGER, first_seen TEXT DEFAULT CURRENT_DATE,
        status TEXT DEFAULT 'new', review TEXT)""")
    return con

def clean(content):
    text = re.sub(r"<[^>]+>", " ", html.unescape(content))
    return " ".join(html.unescape(text).split())

def min_years(text):
    """Lowest 'N years ... experience' figure in a posting, or 0 if none is stated."""
    found = re.findall(r"(\d{1,2})\s*(?:\+|(?:-|–|to)\s*\d{1,2})?\s*\+?\s*years?[^.]{0,60}?experience", text, re.I)
    return min(map(int, found), default=0)

def wanted(title, location, text):
    return bool(re.search(TITLES, title, re.I) and not re.search(TOO_SENIOR, title, re.I)
                and re.search(LOCATIONS, location, re.I) and min_years(text) <= MAX_YEARS)

def skills(text):
    return {name for name, pattern in SKILLS.items()
            if re.search(pattern, text, 0 if name in ("Excel", "React") else re.I)}

def score(text):
    """Share of the posting's listed skills that you have, damped when it lists very few."""
    need = skills(text)
    return round(100 * len(need & MY_SKILLS) / (len(need) + 2))

def save(con, company, jobs):
    con.execute("UPDATE jobs SET open=0 WHERE company=?", (company,))
    kept = 0
    for j in jobs:
        title, location, text = j["title"], j["location"]["name"], clean(j.get("content", ""))
        if not wanted(title, location, text):
            continue
        con.execute("""INSERT INTO jobs (url, company, title, location, text, open) VALUES (?,?,?,?,?,1)
            ON CONFLICT(url) DO UPDATE SET title=excluded.title, location=excluded.location,
            text=excluded.text, open=1""", (j["absolute_url"], company, title, location, text))
        kept += 1
    con.commit()
    return kept

def fetch():
    con = db()
    for company in COMPANIES:
        url = f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs?content=true"
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                jobs = json.load(r)["jobs"]
        except Exception as e:
            print(f"{company}: skipped ({e})")
            continue
        print(f"{company}: {save(con, company, jobs)} matches out of {len(jobs)}")

def ranked(con):
    rows = [dict(r) for r in con.execute("SELECT * FROM jobs WHERE open=1")]
    for r in rows:
        need = skills(r["text"])
        r["score"] = score(r["text"])
        r["missing"] = sorted(need - MY_SKILLS)
    return sorted(rows, key=lambda r: -r["score"])

if __name__ == "__main__":
    fetch()
