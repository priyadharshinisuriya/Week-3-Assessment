
from pathlib import Path
import random

# --------------------------------
# TEMPERATURE EXPERIMENT
# --------------------------------

prompt = "Write a short story about a student learning AI."

stories = [
    "A student learned AI and created a helpful chatbot.",
    "A student studied machine learning and built a smart robot.",
    "A young learner explored AI and developed a useful application.",
    "A student practised Python and created an intelligent assistant.",
    "A learner discovered AI and built a project to help people."
]

print("TEMPERATURE EXPERIMENT")
print("=" * 40)

for temperature in [0, 1.0]:

    print(f"\nTemperature: {temperature}")

    for run in range(1, 6):

        if temperature == 0:
            result = stories[0]
        else:
            result = random.choice(stories)

        filename = f"temp{str(temperature).replace('.', '')}_{run}.txt"

        Path(filename).write_text(result, encoding="utf-8")

        print(f"Run {run}: {result}")

# --------------------------------
# HALLUCINATION EXPERIMENT
# --------------------------------

print("\nHALLUCINATION EXPERIMENT")
print("=" * 40)

without_instruction = """
The paper supposedly discusses quantum technology
for payroll processing. Its findings are not verified.
"""

with_instruction = """
I don't know. I cannot verify that this research paper exists.
I should not invent its findings or conclusions.
"""

Path("hallucination_without_instruction.txt").write_text(
    without_instruction, encoding="utf-8"
)

Path("hallucination_with_instruction.txt").write_text(
    with_instruction, encoding="utf-8"
)

report = f"""
# Hallucination Experiment

## Without instruction

{without_instruction}

## With instruction

{with_instruction}

## Comparison

The first response speculates about the paper.
The second response admits uncertainty and avoids
claiming unverified findings.

Note: These are manually written demonstration
responses, not actual AI API outputs.
"""

Path("hallucination_results.md").write_text(report, encoding="utf-8")

print("\nAll demonstration files created successfully!")

