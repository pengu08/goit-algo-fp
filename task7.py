"""
Симуляція кидків двох кубиків методом Монте-Карло.

Програма імітує велику кількість кидків двох кубиків,
обчислює ймовірності кожної можливої суми та порівнює
результати з аналітичними розрахунками.
"""

import random
import matplotlib.pyplot as plt


def monte_carlo_dice_simulation(num_simulations=100000):
    """
    Симулює кидки двох кубиків методом Монте-Карло.
    
    Args:
        num_simulations: кількість симуляцій кидків
        
    Returns:
        dict: словник з сумами та їх частотами
        
    Часова складність: O(n), де n - кількість симуляцій
    """
    # Словник для підрахунку частот
    sum_counts = {i: 0 for i in range(2, 13)}
    
    # Симулюємо кидки
    for _ in range(num_simulations):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        dice_sum = dice1 + dice2
        sum_counts[dice_sum] += 1
    
    return sum_counts


def calculate_probabilities(sum_counts, num_simulations):
    """
    Обчислює ймовірності на основі частот.
    
    Args:
        sum_counts: словник з частотами сум
        num_simulations: загальна кількість симуляцій
        
    Returns:
        dict: словник з ймовірностями у відсотках
    """
    probabilities = {}
    for dice_sum, count in sum_counts.items():
        probabilities[dice_sum] = (count / num_simulations) * 100
    
    return probabilities


def get_analytical_probabilities():
    """
    Повертає аналітичні ймовірності для кидків двох кубиків.
    
    Returns:
        dict: словник з теоретичними ймовірностями у відсотках
    """
    # Кількість комбінацій для кожної суми
    combinations = {
        2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6,
        8: 5, 9: 4, 10: 3, 11: 2, 12: 1
    }
    
    total_combinations = 36
    probabilities = {}
    
    for dice_sum, count in combinations.items():
        probabilities[dice_sum] = (count / total_combinations) * 100
    
    return probabilities


def print_comparison_table(monte_carlo_prob, analytical_prob):
    """
    Виводить таблицю порівняння результатів.
    
    Args:
        monte_carlo_prob: ймовірності з симуляції
        analytical_prob: аналітичні ймовірності
    """
    print("=" * 70)
    print(f"{'Сума':<6} {'Монте-Карло':<20} {'Аналітична':<20} {'Різниця':<15}")
    print("=" * 70)
    
    for dice_sum in range(2, 13):
        mc_prob = monte_carlo_prob[dice_sum]
        an_prob = analytical_prob[dice_sum]
        diff = abs(mc_prob - an_prob)
        
        print(f"{dice_sum:<6} {mc_prob:>6.2f}%{'':<13} {an_prob:>6.2f}%{'':<13} {diff:>6.4f}%")
    
    print("=" * 70)


def plot_probabilities(monte_carlo_prob, analytical_prob):
    """
    Створює графік порівняння ймовірностей.
    
    Args:
        monte_carlo_prob: ймовірності з симуляції
        analytical_prob: аналітичні ймовірності
    """
    sums = list(range(2, 13))
    mc_values = [monte_carlo_prob[s] for s in sums]
    an_values = [analytical_prob[s] for s in sums]
    
    x = range(len(sums))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    bars1 = ax.bar([i - width/2 for i in x], mc_values, width, 
                    label='Монте-Карло', color='skyblue', alpha=0.8)
    bars2 = ax.bar([i + width/2 for i in x], an_values, width, 
                    label='Аналітична', color='orange', alpha=0.8)
    
    ax.set_xlabel('Сума на кубиках', fontsize=12)
    ax.set_ylabel('Ймовірність (%)', fontsize=12)
    ax.set_title('Порівняння ймовірностей: Монте-Карло vs Аналітична', fontsize=14)
    ax.set_xticks(x)
    ax.set_xticklabels(sums)
    ax.legend()
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    # Кількість симуляцій
    num_simulations = 1000000
    
    print(f"\nСимуляція {num_simulations:,} кидків двох кубиків методом Монте-Карло\n")
    
    # Виконуємо симуляцію
    sum_counts = monte_carlo_dice_simulation(num_simulations)
    
    # Обчислюємо ймовірності
    monte_carlo_prob = calculate_probabilities(sum_counts, num_simulations)
    analytical_prob = get_analytical_probabilities()
    
    # Виводимо таблицю порівняння
    print_comparison_table(monte_carlo_prob, analytical_prob)
    
    # Обчислюємо середню абсолютну помилку
    total_error = sum(abs(monte_carlo_prob[s] - analytical_prob[s]) 
                     for s in range(2, 13))
    avg_error = total_error / 11
    
    print(f"\nСередня абсолютна помилка: {avg_error:.4f}%")
    print(f"Кількість симуляцій: {num_simulations:,}")
    
    # Створюємо графік
    plot_probabilities(monte_carlo_prob, analytical_prob)