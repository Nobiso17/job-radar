from collections import Counter
import pandas as pd
import streamlit as st
from radar import db, ranked

con = db()
jobs = ranked(con)
st.title("Job radar")
if not jobs:
    st.info("No jobs yet. Run: python radar.py")
    st.stop()

status = st.sidebar.selectbox("Show", ["new", "applied", "interview", "rejected", "hidden"])
for j in [j for j in jobs if j["status"] == status][:50]:
    with st.expander(f"{j['score']} · {j['title']} · {j['company']} · seen {j['first_seen']}"):
        st.markdown(f"[Open posting]({j['url']}) · {j['location']}")
        st.write("Skills you're missing:", ", ".join(j["missing"]) or "none detected")
        if j["review"]:
            st.text(j["review"])
        choices = ["new", "applied", "interview", "rejected", "hidden"]
        pick = st.selectbox("Status", choices, choices.index(j["status"]), key=j["url"])
        if pick != j["status"]:
            con.execute("UPDATE jobs SET status=? WHERE url=?", (pick, j["url"]))
            con.commit()
            st.rerun()

st.subheader("Most requested skills you don't list")
gaps = Counter(s for j in jobs for s in j["missing"])
if gaps:
    st.bar_chart(pd.DataFrame(gaps.most_common(10), columns=["skill", "jobs"]), x="skill", y="jobs")
