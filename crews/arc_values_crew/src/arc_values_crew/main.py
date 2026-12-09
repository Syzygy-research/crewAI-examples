#!/usr/bin/env python
import sys

from dotenv import load_dotenv

from arc_values_crew.crew import ArcValuesCrew

# Load environment variables from .env file
load_dotenv()

DEFAULT_JOB = (
    "Submit the nightly settlement effect for batch 42 to the "
    "downstream ledger."
)


def run():
    """
    Run the ARC values crew on one job whose submission fails.
    """
    inputs = {
        "job": sys.argv[1] if len(sys.argv) > 1 else DEFAULT_JOB,
    }

    print(f"Starting the ARC values crew for job: {inputs['job']}")
    crew_result = ArcValuesCrew().crew().kickoff(inputs=inputs)
    print("Crew run completed")
    return crew_result


def train():
    """
    Train the ARC values crew for a given number of iterations.
    """
    inputs = {"job": DEFAULT_JOB}
    try:
        ArcValuesCrew().crew().train(
            n_iterations=int(sys.argv[1]), inputs=inputs, filename=sys.argv[2]
        )
        print("Training completed successfully.")
    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")


if __name__ == "__main__":
    print("## Welcome to the ARC Values Crew")
    print("-----------------------------------")

    try:
        result = run()
        print("\n\n########################")
        print("## Crew Report")
        print("########################\n")
        print(result)
    except Exception as e:
        print(f"An error occurred: {e}")
