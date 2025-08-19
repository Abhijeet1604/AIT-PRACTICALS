
#NAME : Abhijeet Chavan
#ROLL NO. TY A-51
# PRACTICAL 1

def water_jug_problem_loop():
    max_a = 3
    max_b = 5
    target = 4

    a = 0
    b = 0
    steps = []

    while True:
    
        if b == 0:
            b = max_b
            steps.append((a, b))
            if b == target:
                break

        
        transfer = min(max_a - a, b)
        a += transfer
        b -= transfer
        steps.append((a, b))
        if b == target:
            break

        
        if a == max_a:
            a = 0
            steps.append((a, b))
            if b == target:
                break

    print("Steps to reach target:")
    step_number = 1
    for step in steps:
        x, y = step
        print(f"Step {step_number}: Jug A = {x}, Jug B = {y}")
        step_number += 1

water_jug_problem_loop()
