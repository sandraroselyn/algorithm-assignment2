# Job Scheduling using Greedy Algorithm (Job Sequencing with Deadlines)

class Job:
    def __init__(self, job_id, deadline, profit):
        self.job_id = job_id
        self.deadline = deadline
        self.profit = profit


def job_scheduling(jobs):

    # Sort jobs based on profit (descending)
    jobs.sort(key=lambda x: x.profit, reverse=True)

    max_deadline = max(job.deadline for job in jobs)

    slots = [None] * max_deadline
    total_profit = 0

    steps = []
    steps.append("Jobs sorted by profit (descending):\n")

    for job in jobs:
        steps.append(f"Checking job {job.job_id} (Deadline={job.deadline}, Profit={job.profit})\n")

        for i in range(job.deadline - 1, -1, -1):

            if slots[i] is None:
                slots[i] = job.job_id
                total_profit += job.profit
                steps.append(f"Placed job {job.job_id} in slot {i+1}\n")
                break
        else:
            steps.append(f"No slot available for job {job.job_id}\n")

    return slots, total_profit, steps


# Example Job Data
jobs = [
    Job("J1", 2, 100),
    Job("J2", 1, 19),
    Job("J3", 2, 27),
    Job("J4", 1, 25),
    Job("J5", 3, 15)
]

schedule, profit, steps = job_scheduling(jobs)

# Prepare Output
output = []
output.append("JOB SCHEDULING PROBLEM\n")
output.append("\nJob List (JobID, Deadline, Profit):\n")

for j in jobs:
    output.append(f"{j.job_id}   Deadline:{j.deadline}   Profit:{j.profit}\n")

output.append("\nScheduling Steps:\n")
output.extend(steps)

output.append("\nFinal Job Schedule:\n")
for i, job in enumerate(schedule):
    output.append(f"Slot {i+1} : {job}\n")

output.append(f"\nTotal Profit: {profit}\n")

# Time Complexity
output.append("\nTime Complexity: O(n log n + n*d)\n")
output.append("Where n = number of jobs, d = maximum deadline\n")

# Save to file
with open("job_scheduling_output.txt", "w") as f:
    f.writelines(output)

# Display output
for line in output:
    print(line, end="")