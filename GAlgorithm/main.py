import random


class Chromosome:
    def __init__(self, gene_length):
        self.genes = [random.uniform(0, 10) for _ in range(gene_length)]
        self.fitness = 0.0


def initialize_population(pop_size, gene_length):
    return [Chromosome(gene_length) for _ in range(pop_size)]


def evaluate_fitness(chromosome, bt_root, simulation_steps):
    pass
    # state = SimulationState(chromosome.genes)
    #
    # for _ in range(simulation_steps):
    #     bt_root.tick(state)
    #
    # chromosome.fitness = state.score


def selection_tournament(population, tournament_size=5):
    participants = random.sample(population, tournament_size)
    return max(participants, key=lambda x: x.fitness)


def crossover(parent1, parent2):
    child = Chromosome(len(parent1.genes))

    split_point = random.randint(1, len(parent1.genes) - 1)

    child.genes[:split_point] = parent1.genes[:split_point]
    child.genes[split_point:] = parent2.genes[split_point:]
    return child


def mutation(chromosome, mutation_rate=0.1, mutation_strength=0.5):
    for i in range(len(chromosome.genes)):
        if random.random() < mutation_rate:
            chromosome.genes[i] += random.uniform(-mutation_strength, mutation_strength)
            chromosome.genes[i] = max(0, min(10, chromosome.genes[i]))
