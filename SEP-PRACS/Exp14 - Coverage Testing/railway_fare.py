"""
Experiment 14 - Program under test: railway fare calculator

Rules
  * age must be 0 or more and distance must be more than 0, otherwise ValueError
  * base fare  = Rs 2 per km
  * child  (age < 12)  : 50% concession
  * senior (age >= 60) : 40% concession
  * Tatkal booking adds a flat Rs 100

Statements are numbered S1..S10 and the 4 decisions D1..D4 give 8 branches B1..B8,
so they can be matched with the test plan.
"""


def calculate_fare(age, distance, is_tatkal):
    if age < 0 or distance <= 0:                 # S1   D1: B1 = True, B2 = False
        raise ValueError("Invalid age or distance")   # S2
    fare = distance * 2                          # S3
    if age < 12:                                 # S4   D2: B3 = True (child), B4 = False
        fare = fare * 0.5                        # S5
    elif age >= 60:                              # S6   D3: B5 = True (senior), B6 = False (adult)
        fare = fare * 0.6                        # S7
    if is_tatkal:                                # S8   D4: B7 = True (Tatkal), B8 = False (normal)
        fare = fare + 100                        # S9
    return round(fare, 2)                        # S10
