import random
from algorithms import astar_search


def run_genetic_optimization(start, goal, grid, rows, cols):
    # إعدادات الخوارزمية الجينية (Genetic Algorithm Parameters)
    POP_SIZE = 12
    GENERATIONS = 10

    # 1. إنشاء مجتمع أولي (Initial Population) من الأوزان العشوائية
    population = [random.uniform(0.5, 3.0) for _ in range(POP_SIZE)]

    for _ in range(GENERATIONS):
        # 2. تقييم اللياقة (Fitness Evaluation)
        # اللياقة هنا هي عدد العقد المستكشفة (كلما قل العدد كان الوزن أفضل)
        scored_pop = []
        for weight in population:
            _, nodes = astar_search(start, goal, grid, weight, rows, cols)
            scored_pop.append((nodes, weight))

        # ترتيب الأوزان من الأفضل للأقل كفاءة
        scored_pop.sort()

        # 3. الاختيار (Selection): نختار أفضل وزنين (النخبة)
        next_gen = [scored_pop[0][1], scored_pop[1][1]]

        # 4. التزاوج والطفرة (Crossover & Mutation) لتكملة الجيل الجديد
        while len(next_gen) < POP_SIZE:
            p1, p2 = random.sample(next_gen[:2], 2)
            child = (p1 + p2) / 2  # التزاوج (متوسط الأبوين)
            if random.random() < 0.3:  # طفرة بنسبة 30%
                child += random.uniform(-0.4, 0.4)
            next_gen.append(max(0.5, min(3.0, child)))

        population = next_gen

    return population[0]  # إرجاع أفضل وزن تم التوصل إليه