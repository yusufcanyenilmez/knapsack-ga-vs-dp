import numpy as np
import time
import random


# --- VERİ ÜRETİMİ ---
def generate_data(n):
    weights = np.random.randint(1, 51, size=n)
    values = np.random.randint(10, 101, size=n)
    capacity = int(np.sum(weights) * 0.3)
    return weights, values, capacity


# --- Dinamik Programlama ---
def knapsack_dp_optimized(weights, values, capacity, n):
    if n * capacity > 10 ** 8:
        return "Memory Risk (Limit Aşıldı)"

    try:
        # 2D matris yerine 1D array kullanarak bellek tasarrufu sağlıyoruz
        dp = np.zeros(capacity + 1, dtype=np.int32)
        for i in range(n):
            w_i = weights[i]
            v_i = values[i]
            # Geriye doğru tarama yaparak aynı öğenin tekrar alınmasını önleriz
            for w in range(capacity, w_i - 1, -1):
                if v_i + dp[w - w_i] > dp[w]:
                    dp[w] = v_i + dp[w - w_i]
        return dp[capacity]
    except MemoryError:
        return "Memory Risk"


# --- Genetik Algoritma (NUMPY İLE HIZLANDIRILMIŞ) ---
class FastGeneticAlgorithm:
    def __init__(self, weights, values, capacity, pop_size=50, gen_count=100, mut_rate=0.1):
        self.weights = weights
        self.values = values
        self.capacity = capacity
        self.pop_size = pop_size
        self.gen_count = gen_count
        self.mut_rate = mut_rate
        self.n = len(weights)
        # Başlangıç popülasyonunu numpy ile hızlıca oluşturalım
        self.population = np.random.randint(2, size=(pop_size, self.n), dtype=np.int8)

    def calculate_fitness(self, pop):
        # Vektörel çarpım ile çok hızlı toplam ağırlık ve değer hesabı yapıyoruz
        total_weights = np.dot(pop, self.weights)
        total_values = np.dot(pop, self.values)

        # Kapasiteyi aşanlara ceza uygulayalım
        over_limit = total_weights > self.capacity
        penalties = (total_weights - self.capacity) * (total_values / total_weights + 1)
        total_values[over_limit] -= penalties[over_limit].astype(np.int32)

        return np.maximum(0, total_values)

    def run(self):
        for _ in range(self.gen_count):
            fitness_scores = self.calculate_fitness(self.population)

            # Seçim: En iyi bireyleri seç (Tournament / Elitism)
            idx = np.argsort(fitness_scores)[::-1]
            best_parents = self.population[idx[:20]]

            new_pop = list(best_parents[:2])  # Elitizm

            while len(new_pop) < self.pop_size:
                # Çaprazlama
                p1, p2 = random.sample(list(best_parents), 2)
                point = random.randint(1, self.n - 1)
                child = np.concatenate([p1[:point], p2[point:]])

                # Mutasyon
                if random.random() < self.mut_rate:
                    m_idx = random.randint(0, self.n - 1)
                    child[m_idx] = 1 - child[m_idx]

                new_pop.append(child)

            self.population = np.array(new_pop)

        final_fitness = self.calculate_fitness(self.population)
        return np.max(final_fitness)


# --- TEST DÖNGÜSÜ ---
for n in [100, 1000, 10000]:
    w, v, cap = generate_data(n)
    print(f"\n>> TEST N={n} | Kapasite: {cap}")

    # DP Test
    t1 = time.time()
    dp_res = knapsack_dp_optimized(w, v, cap, n)
    t2 = time.time()
    print(f"DP Sonuç: {dp_res} | Süre: {t2 - t1:.4f} sn")

    # GA Test
    t1 = time.time()
    ga = FastGeneticAlgorithm(w, v, cap)
    ga_res = ga.run()
    t2 = time.time()
    print(f"GA Sonuç: {ga_res} | Süre: {t2 - t1:.4f} sn")