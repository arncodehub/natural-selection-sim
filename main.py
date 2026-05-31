# Imports
import random

# Introduction
print("Welcome to Natural Selection Simulator!")
print("This is an educational project designed to simulate natural selection.\n")
input("Press Enter to continue...\n")

# Initialize Duck Population
ducks = []

for i in range(10):
    ducks.append("DD")

for i in range(90):
    ducks.append("dd")

# Main Loop
generation_counter = 1

while True:
    print(f"Generation {generation_counter}.\n")
    
    ## Selection Pressure
    surviving_ducks_dd, total_ducks_dd = ducks.count("dd"), ducks.count("dd")
    surviving_ducks_Dd, total_ducks_Dd = ducks.count("Dd"), ducks.count("Dd")
    surviving_ducks_DD, total_ducks_DD = ducks.count("DD"), ducks.count("DD")

    for duck in ducks[:]:
        if duck == "dd" and random.randint(1, 100) > 70:
            ducks.remove(duck)
            surviving_ducks_dd -= 1

        if duck == "Dd" and random.randint(1, 100) > 80:
            ducks.remove(duck)
            surviving_ducks_Dd -= 1

        if duck == "DD" and random.randint(1, 100) > 90:
            ducks.remove(duck)
            surviving_ducks_DD -= 1

    surviving_ducks = len(ducks)

    ## Print Statistics
    print(f"GENERAL Survival Rate: {surviving_ducks}%")

    try:
        print(f"dd Survival Rate: {surviving_ducks_dd/total_ducks_dd*100:.1f}%")
    except ZeroDivisionError:
        print("No 'dd' ducks exist this generation.")
    
    try:
        print(f"Dd Survival Rate: {surviving_ducks_Dd/total_ducks_Dd*100:.1f}%")
    except ZeroDivisionError:
        print("No 'Dd' ducks exist this generation.")

    try:
        print(f"DD Survival Rate: {surviving_ducks_DD/total_ducks_DD*100:.1f}%")
    except ZeroDivisionError:
        print("No 'DD' ducks exist this generation.")

    ## Check RARE Extinction Condition
    if not ducks:
        print("All ducks have gone extinct!")
        break

    ## Pair Ducks
    new_ducks = []
    random.shuffle(ducks)
    
    print(f"DUCK PAIRS: {ducks}\n")

    for _ in range(0, len(ducks), 2):
        if _ + 1 >= len(ducks):
            break

        parent1 = ducks[_]
        parent2 = ducks[_ + 1]

        if parent1 == parent2 == "dd":
            new_ducks.append("dd")
            new_ducks.append("dd")
        
        if (parent1 == "Dd" and parent2 == "dd") or (parent1 == "dd" and parent2 == "Dd"):
            for i in range(2):
                RNG = random.randint(1, 4)
                if RNG == 1 or RNG == 2:
                    new_ducks.append("Dd")
                else:
                    new_ducks.append("dd")
        
        if (parent1 == "DD" and parent2 == "dd") or (parent1 == "dd" and parent2 == "DD"):
            new_ducks.append("Dd")
            new_ducks.append("Dd")
        
        if parent1 == parent2 == "Dd":
            for i in range(2):
                RNG = random.randint(1, 4)
                if RNG == 1:
                    new_ducks.append("DD")
                elif RNG == 2 or RNG == 3:
                    new_ducks.append("Dd")
                else:
                    new_ducks.append("dd")
        
        if (parent1 == "DD" and parent2 == "Dd") or (parent1 == "Dd" and parent2 == "DD"):
            for i in range(2):
                RNG = random.randint(1, 4)
                if RNG == 1 or RNG == 2:
                    new_ducks.append("DD")
                else:
                    new_ducks.append("Dd")
        
        if parent1 == parent2 == "DD":
            new_ducks.append("DD")
            new_ducks.append("DD")
        
    ## Lock Duck Population to 100
    while len(new_ducks) < 100:
        parent1 = random.randint(0, len(ducks) - 1)
        if parent1 % 2 != 0:
            continue

        parent2 = parent1 + 1
        if parent2 > (len(ducks) - 1):
            continue

        parent1 = ducks[parent1]
        parent2 = ducks[parent2]

        RNG = random.randint(1, 4)

        if parent1 == parent2 == "dd":
            new_ducks.append("dd")
        
        if (parent1 == "Dd" and parent2 == "dd") or (parent1 == "dd" and parent2 == "Dd"):
            if RNG == 1 or RNG == 2:
                new_ducks.append("Dd")
            else:
                new_ducks.append("dd")
        
        if (parent1 == "DD" and parent2 == "dd") or (parent1 == "dd" and parent2 == "DD"):
            new_ducks.append("Dd")
        
        if parent1 == parent2 == "Dd":
            if RNG == 1:
                new_ducks.append("DD")
            elif RNG == 2 or RNG == 3:
                new_ducks.append("Dd")
            else:
                new_ducks.append("dd")
        
        if (parent1 == "DD" and parent2 == "Dd") or (parent1 == "Dd" and parent2 == "DD"):
            if RNG == 1 or RNG == 2:
                new_ducks.append("DD")
            else:
                new_ducks.append("Dd")
        
        if parent1 == parent2 == "DD":
            new_ducks.append("DD")

    ## Statistics
    ducks = new_ducks
    del new_ducks
    print(f"Total Ducks: {len(ducks)}")
    print(f"dd Ducks: {ducks.count('dd')}")
    print(f"Dd Ducks: {ducks.count('Dd')}")
    print(f"DD Ducks: {ducks.count('DD')}")

    generation_counter += 1
    
    input("Press Enter to continue...\n")

