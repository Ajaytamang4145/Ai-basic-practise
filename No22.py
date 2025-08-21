import random

# Problem setup
CHROMOSOME_LENGTH = 5  # 5 bits for numbers from 0 to 31
POPULATION_SIZE = 6
GENERATIONS = 10
MUTATION_RATE = 0.1

# Fitness function: f(x) = x^2
def fitness(chromosome):
    x = int(chromosome, 2)
    return x * x

# Create random binary chromosome
def random_chromosome():
    return ''.join(random.choice('01') for _ in range(CHROMOSOME_LENGTH))

# Selection: Roulette Wheel
def select(population, fitnesses):
    total = sum(fitnesses)
    pick = random.uniform(0, total)
    current = 0
    for chromosome, fit in zip(population, fitnesses):
        current += fit
        if current >= pick:
            return chromosome

# Crossover: Single-point
def crossover(p1, p2):
    point = random.randint(1, CHROMOSOME_LENGTH - 1)
    return p1[:point] + p2[point:], p2[:point] + p1[point:]

# Mutation: Flip random bit
def mutate(chromosome):
    if random.random() < MUTATION_RATE:
        idx = random.randint(0, CHROMOSOME_LENGTH - 1)
        new_bit = '1' if chromosome[idx] == '0' else '0'
        chromosome = chromosome[:idx] + new_bit + chromosome[idx + 1:]
    return chromosome

# Genetic Algorithm Main Loop
def genetic_algorithm():
    # Initial population
    population = [random_chromosome() for _ in range(POPULATION_SIZE)]

    for gen in range(GENERATIONS):
        fitnesses = [fitness(ch) for ch in population]
        print(f"\nGeneration {gen + 1}")
        for ch, fit in zip(population, fitnesses):
            print(f"Chromosome: {ch} (Decimal: {int(ch,2)}), Fitness: {fit}")

        # Create next generation
        next_gen = []
        for _ in range(POPULATION_SIZE // 2):
            parent1 = select(population, fitnesses)
            parent2 = select(population, fitnesses)
            child1, child2 = crossover(parent1, parent2)
            next_gen.append(mutate(child1))
            next_gen.append(mutate(child2))

        population = next_gen

    # Final best solution
    best = max(population, key=lambda ch: fitness(ch))
    print(f"\nBest solution: {best} (Decimal: {int(best,2)}), Fitness: {fitness(best)}")

# Run the GA
genetic_algorithm()
print("Name: Ajay Tamang, Roll no:94")
