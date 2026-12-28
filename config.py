# Board names come from job links, e.g. job-boards.greenhouse.io/stripe -> "stripe"
COMPANIES = ["amazon", "netflix", "capitalone", "stripe", "databricks", "datadog", "mongodb", "cloudflare", "robinhood", "airbnb"]
TITLES = r"data (scientist|engineer|analyst)|analytics|machine learning|\b(ai|ml)\b|software engineer"
TOO_SENIOR = r"\b(senior|sr\.?|staff|principal|lead|manager|director|head|intern|phd|ii+|[2-5])\b"
LOCATIONS = r"new york|\bnyc\b|new jersey|jersey city|hoboken|\bNY\b|\bNJ\b|remote.{0,15}\b(US|USA|United States)\b|\b(US|USA|United States)\b.{0,15}remote"
MAX_YEARS = 2

MY_SKILLS = {"SQL", "Python", "Airflow", "dbt", "Snowflake", "BigQuery", "Postgres", "Kafka", "Docker",
             "AWS", "Tableau", "FastAPI", "Django", "React", "Streamlit", "TensorFlow", "LangGraph", "Git", "LLMs", "Agents"}

SKILLS = {s: rf"\b{s}\b" for s in MY_SKILLS | {"Spark", "Kubernetes", "Terraform", "Java", "Scala",
          "Looker", "PyTorch", "pandas", "scikit-learn", "Databricks", "Redshift", "Excel"}}
SKILLS.update({"Postgres": r"\bpostgres(ql)?\b", "LLMs": r"\bllms?\b|large language model",
               "Go": r"\bGolang\b", "A/B testing": r"a/b test|experimentation",
               "Statistics": r"\bstatistic", "Power BI": r"power ?bi"})
