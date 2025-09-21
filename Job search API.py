import os
import requests
from dotenv import load_dotenv

# =======================
# LOAD ENVIRONMENT VARIABLES
# =======================
load_dotenv()  # Load variables from .env file
FREELANCER_TOKEN = os.getenv("FREELANCER_API_TOKEN")


# =======================
# FREELANCER API
# =======================
def get_freelancer_jobs(token):
    url = "https://www.freelancer.com/api/projects/0.1/projects/active/"
    headers = {
        "Authorization": f"Bearer {token}"
    }
    params = {
        "jobs[]": "3",  # Example filter: job category "Python"
        "limit": 5
    }

    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"⚠️ Error fetching Freelancer jobs: {e}")
        return []

    jobs = []
    for project in data.get("result", {}).get("projects", []):
        jobs.append({
            "title": project.get("title"),
            "company": "Freelancer Client",
            "budget": f"{project.get('budget', {}).get('minimum', 'N/A')} - "
                      f"{project.get('budget', {}).get('maximum', 'N/A')} USD",
            "source": "Freelancer",
            "url": f"https://www.freelancer.com/projects/{project.get('seo_url', '')}"
        })
    return jobs


# =======================
# REMOTIVE API
# =======================
def get_remotive_jobs():
    url = "https://remotive.com/api/remote-jobs?search=python"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"⚠️ Error fetching Remotive jobs: {e}")
        return []

    jobs = []
    for job in data.get("jobs", [])[:5]:
        jobs.append({
            "title": job["title"],
            "company": job["company_name"],
            "budget": "N/A",
            "source": "Remotive",
            "url": job["url"]
        })
    return jobs


# =======================
# MAIN PROGRAM
# =======================
if __name__ == "__main__":
    # Get jobs from both APIs
    freelancer_jobs = get_freelancer_jobs(FREELANCER_TOKEN)
    remotive_jobs = get_remotive_jobs()

    # Merge into one list
    all_jobs = freelancer_jobs + remotive_jobs

    # Print combined job board
    print("\n=== Unified Python Job Board ===\n")
    for job in all_jobs:
        print(f"- {job['title']} at {job['company']} [{job['source']}]")
        print(f"  Budget: {job['budget']}")
        print(f"  Apply: {job['url']}\n")
