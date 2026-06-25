class MatchAgent:

    def load_skills(self):

        with open(
            "config/skills.txt",
            "r"
        ) as file:

            return [
                skill.strip().lower()
                for skill in file.readlines()
            ]

    def analyze_job(
        self,
        job_description
    ):

        my_skills = self.load_skills()

        jd = job_description.lower()

        required_skills = [
            "aws",
            "docker",
            "kubernetes",
            "terraform",
            "helm",
            "argocd",
            "jenkins",
            "linux",
            "python",
            "git",
            "ci/cd",
            "eks"
        ]

        jd_skills = []

        for skill in required_skills:

            if skill in jd:
                jd_skills.append(skill)

        matched_skills = []
        missing_skills = []

        for skill in jd_skills:

            if skill in my_skills:
                matched_skills.append(skill)

            else:
                missing_skills.append(skill)

        if len(jd_skills) == 0:
            score = 0
        else:
            score = int(
                len(matched_skills)
                /
                len(jd_skills)
                * 100
            )

        return {
            "score": score,
            "matched": matched_skills,
            "missing": missing_skills
        }