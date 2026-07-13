from grader import grade_job

with open("sample_jobs/software_engineer.txt", "r") as file:
    job_description = file.read()

result = grade_job(job_description)

print("\n========== JOB GRADING RESULT ==========\n")
print(result)