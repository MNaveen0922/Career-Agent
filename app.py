from agents.match_agent import MatchAgent
from agents.email_agent import EmailAgent

match_agent = MatchAgent()

email_agent = EmailAgent()

job_description = """
Cloud DevOps Engineer

Required Skills:

AWS
Docker
Kubernetes
Helm
ArgoCD
Terraform
"""

result = match_agent.analyze_job(
    job_description
)

email_agent.send_notification(
    company="Amazon",
    role="DevOps Engineer",
    score=result["score"],
    matched=result["matched"],
    missing=result["missing"]
)