import sqlite3

class DatabaseAgent:

    def __init__(self):

        self.conn = sqlite3.connect("jobs.db")
        self.cursor = self.conn.cursor()

    def create_table(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            company TEXT,

            role TEXT,

            source TEXT,

            UNIQUE(company, role)
        )
        """)

        self.conn.commit()

    def job_exists(
        self,
        company,
        role
    ):

        self.cursor.execute(
            """
            SELECT *
            FROM jobs
            WHERE company = ?
            AND role = ?
            """,
            (company, role)
        )

        return self.cursor.fetchone()

    def save_job(
        self,
        company,
        role,
        source
    ):

        if not self.job_exists(
            company,
            role
        ):

            self.cursor.execute(
                """
                INSERT INTO jobs
                (
                    company,
                    role,
                    source
                )
                VALUES
                (?, ?, ?)
                """,
                (
                    company,
                    role,
                    source
                )
            )

            self.conn.commit()

            print(
                f"NEW JOB: {company} - {role}"
            )

            return True

        print(
            f"EXISTS: {company} - {role}"
        )

        return False

    def close(self):

        self.conn.close()