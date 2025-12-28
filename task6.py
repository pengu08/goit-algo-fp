"""
Розв'язання задачі вибору їжі з найбільшою калорійністю в межах бюджету.

Використовує два підходи:
1. Жадібний алгоритм - вибирає страви за співвідношенням калорій/вартість
2. Динамічне програмування - знаходить оптимальний набір страв
"""


def greedy_algorithm(items, budget):
    """
    Жадібний алгоритм для вибору страв з максимальною калорійністю.
    
    Вибирає страви за найкращим співвідношенням калорій до вартості,
    не перевищуючи бюджет.
    
    Args:
        items: словник {назва: {"cost": вартість, "calories": калорії}}
        budget: доступний бюджет
        
    Returns:
        dict: вибрані страви та їх кількість
        
    Часова складність: O(n log n) через сортування
    """
    # Обчислюємо співвідношення калорій/вартість для кожної страви
    ratio_items = []
    for name, data in items.items():
        ratio = data["calories"] / data["cost"]
        ratio_items.append((name, data["cost"], data["calories"], ratio))
    
    # Сортуємо за співвідношенням (від більшого до меншого)
    ratio_items.sort(key=lambda x: x[3], reverse=True)
    
    total_cost = 0
    total_calories = 0
    selected_items = {}
    
    # Жадібно вибираємо страви
    for name, cost, calories, ratio in ratio_items:
        if total_cost + cost <= budget:
            selected_items[name] = 1
            total_cost += cost
            total_calories += calories
    
    return {
        "items": selected_items,
        "total_cost": total_cost,
        "total_calories": total_calories
    }


def dynamic_programming(items, budget):
    """
    Алгоритм динамічного програмування для вибору страв.
    
    Розв'язує задачу про рюкзак (0/1 knapsack problem) для знаходження
    оптимального набору страв з максимальною калорійністю.
    
    Args:
        items: словник {назва: {"cost": вартість, "calories": калорії}}
        budget: доступний бюджет
        
    Returns:
        dict: оптимальний набір страв та їх кількість
        
    Часова складність: O(n * budget)
    Просторова складність: O(n * budget)
    """
    # Перетворюємо словник на список
    item_list = list(items.items())
    n = len(item_list)
    
    # Створюємо таблицю DP
    # dp[i][w] = максимальна калорійність при використанні перших i страв з бюджетом w
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]
    
    # Заповнюємо таблицю
    for i in range(1, n + 1):
        name, data = item_list[i - 1]
        cost = data["cost"]
        calories = data["calories"]
        
        for w in range(budget + 1):
            # Не беремо поточну страву
            dp[i][w] = dp[i - 1][w]
            
            # Беремо поточну страву, якщо вистачає бюджету
            if cost <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - cost] + calories)
    
    # Відновлюємо набір страв
    selected_items = {}
    w = budget
    total_calories = dp[n][budget]
    
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            name, data = item_list[i - 1]
            selected_items[name] = 1
            w -= data["cost"]
    
    # Обчислюємо загальну вартість
    total_cost = sum(items[name]["cost"] for name in selected_items)
    
    return {
        "items": selected_items,
        "total_cost": total_cost,
        "total_calories": total_calories
    }


if __name__ == "__main__":
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }
    
    budget = 100
    
    print(f"Бюджет: {budget} грн\n")
    
    # Жадібний алгоритм
    greedy_result = greedy_algorithm(items, budget)
    print("Жадібний алгоритм:")
    print(f"  Вибрані страви: {list(greedy_result['items'].keys())}")
    print(f"  Загальна вартість: {greedy_result['total_cost']} грн")
    print(f"  Загальна калорійність: {greedy_result['total_calories']} cal")
    
    # Виводимо співвідношення для розуміння
    print("\n  Співвідношення калорій/вартість:")
    for name in greedy_result['items']:
        ratio = items[name]["calories"] / items[name]["cost"]
        print(f"    {name}: {ratio:.2f} cal/грн")
    
    print("\n" + "="*50 + "\n")
    
    # Динамічне програмування
    dp_result = dynamic_programming(items, budget)
    print("Динамічне програмування:")
    print(f"  Вибрані страви: {list(dp_result['items'].keys())}")
    print(f"  Загальна вартість: {dp_result['total_cost']} грн")
    print(f"  Загальна калорійність: {dp_result['total_calories']} cal")