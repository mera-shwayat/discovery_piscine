import subprocess
import random
from pathlib import Path

BINARY = Path(__file__).resolve().parent / "cellular"


def evaluate(freqs):
    data = subprocess.run([str(BINARY), str(freqs[0]), str(freqs[1]), str(freqs[2]), str(freqs[3])],
                          capture_output=True, text=True)
    lines = data.stdout.splitlines()
    score = []
    for line in lines[1:]:
        parts = line.split(":")
        score.append(float(parts[1]))
    return score


def fitness(score):
    total = sum(score)
    weakest = min(score)
    return total + weakest * 5


def create_random_freqs():
    freqs = []
    for i in range(4):
        freqs.append(random.uniform(45.0, 50.0))
    return freqs


def create_population(size):
    population = []
    for i in range(size):
        population.append(create_random_freqs())
    return population


def get_fitness(freqs):
    return fitness(evaluate(freqs))


def selection(population, keep):
    ordered = sorted(population, key=get_fitness, reverse=True)
    return ordered[:keep]


def crossover(parent1, parent2):
    child = []
    for i in range(4):
        child.append(random.choice([parent1[i], parent2[i]]))
    return child


def mutate(freqs, rate, strength):
    mutated = []
    for i in range(4):
        value = freqs[i]
        if random.random() < rate:
            value = value + random.uniform(-strength, strength)
            value = max(45.0, min(50.0, value))
        mutated.append(value)
    return mutated


def next_generation(best, size, rate, strength):
    population = list(best)
    while len(population) < size:
        parents = random.sample(best, 2)
        child = crossover(parents[0], parents[1])
        child = mutate(child, rate, strength)
        population.append(child)
    return population


def run(size, generations, keep, rate, strength):
    population = create_population(size)
    for generation in range(generations):
        best = selection(population, keep)
        score = evaluate(best[0])
        print("Generation", generation + 1, best[0], score, fitness(score))
        population = next_generation(best, size, rate, strength)
    return selection(population, 1)[0]


def ask(text, default, kind):
    answer = input(f"{text} [{default}]: ")
    try:
        return kind(answer)
    except ValueError:
        return default


size = max(2, ask("Population size", 1000, int))
generations = max(1, ask("Generations", 20, int))
rate = ask("Mutation rate", 0.2, float)
strength = ask("Mutation strength", 0.5, float)
keep = max(2, size // 5)

try:
    best_answer = run(size, generations, keep, rate, strength)
    print("Best settings:", best_answer)
    print("Quality:", evaluate(best_answer))
except OSError as error:
    print("Error: could not run cellular:", error)