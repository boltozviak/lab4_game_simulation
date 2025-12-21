#!/usr/bin/env python3
"""
Тестовый скрипт для проверки героев и инвентаря
"""

# Для тестирования без pygame
import sys
import os
from unittest.mock import MagicMock, Mock

# Добавляем путь к src
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Создаем более детальный мок для pygame
pygame_mock = MagicMock()
pygame_sprite_mock = MagicMock()

# Мокируем Sprite класс
class MockSprite:
    def __init__(self):
        pass

pygame_sprite_mock.Sprite = MockSprite
pygame_mock.sprite = pygame_sprite_mock
pygame_mock.image = MagicMock()
pygame_mock.image.load = MagicMock(return_value=MagicMock(
    convert_alpha=MagicMock(return_value=MagicMock(
        get_rect=MagicMock(return_value=MagicMock(bottomleft=(0, 0)))
    ))
))

# Устанавливаем моки
sys.modules['pygame'] = pygame_mock
sys.modules['pygame.sprite'] = pygame_sprite_mock

from src.base_classes.team_resources import Inventory, InventoryState
from src.heroes import Gambler, Priest
from src.base_classes.character import Character


def test_inventory():
    """Тестирование системы инвентаря"""
    print("=" * 50)
    print("ТЕСТ 1: Система инвентаря")
    print("=" * 50)
    
    inv = Inventory(initial_debt=1000)
    
    # Тест добавления денег
    inv.add_money(500)
    assert inv.money == 500, "Ошибка добавления денег"
    print("✓ Добавление денег работает")
    
    # Тест добавления предметов
    inv.add_item("Энергетик")
    inv.add_item("Энергетик")
    inv.add_item("Каша")
    assert inv.get_item_count("Энергетик") == 2, "Ошибка добавления предмета"
    assert inv.get_item_count("Каша") == 1, "Ошибка добавления предмета"
    print("✓ Добавление предметов работает")
    
    # Тест использования предмета
    result = inv.use_item("Энергетик")
    assert result == True, "Ошибка использования предмета"
    assert inv.get_item_count("Энергетик") == 1, "Неверное количество после использования"
    print("✓ Использование предметов работает")
    
    # Тест использования отсутствующего предмета
    result = inv.use_item("Несуществующий предмет")
    assert result == False, "Должен вернуть False для несуществующего предмета"
    print("✓ Обработка отсутствующих предметов работает")
    
    # Тест оплаты долга
    inv.pay_debt(300)
    assert inv.money == 200, "Неверная сумма после оплаты"
    assert inv.current_debt == 700, "Неверный долг после оплаты"
    print("✓ Оплата долга работает")
    
    # Тест проверки долга
    assert not inv.debt_paid(), "Долг не должен быть погашен"
    inv.add_money(700)
    inv.pay_debt(700)
    assert inv.debt_paid(), "Долг должен быть погашен"
    print("✓ Проверка погашения долга работает")
    
    print("\n✅ Все тесты инвентаря пройдены!\n")


def test_character_mechanics():
    """Тестирование механики персонажей"""
    print("=" * 50)
    print("ТЕСТ 2: Механика персонажей")
    print("=" * 50)
    
    # Создаем мок-персонажа
    class TestCharacter(Character):
        def unique_ability(self, targets):
            pass
    
    char = TestCharacter("Test", "fake_path.png", 0, 0, max_hp=100, max_energy=50)
    
    # Тест получения урона
    damage = char.take_damage(30)
    assert damage == 30, "Неверный урон"
    assert char.curr_hp == 70, "Неверное HP после урона"
    assert char.is_alive, "Персонаж должен быть жив"
    print("✓ Получение урона работает")
    
    # Тест смерти
    char.take_damage(70)
    assert char.curr_hp == 0, "HP должно быть 0"
    assert not char.is_alive, "Персонаж должен быть мертв"
    print("✓ Смерть персонажа работает")
    
    # Тест лечения
    char.is_alive = True  # Воскрешаем для теста
    char.curr_hp = 50
    healed = char.heal(30)
    assert healed == 30, "Неверное количество восстановленного HP"
    assert char.curr_hp == 80, "Неверное HP после лечения"
    print("✓ Лечение работает")
    
    # Тест лечения сверх максимума
    char.heal(50)
    assert char.curr_hp == 100, "HP не должно превышать максимум"
    print("✓ Ограничение максимального HP работает")
    
    # Тест использования энергии
    result = char.use_energy(20)
    assert result == True, "Должно быть достаточно энергии"
    assert char.curr_energy == 30, "Неверная энергия после использования"
    print("✓ Использование энергии работает")
    
    # Тест недостатка энергии
    result = char.use_energy(50)
    assert result == False, "Не должно хватить энергии"
    assert char.curr_energy == 30, "Энергия не должна измениться"
    print("✓ Проверка недостатка энергии работает")
    
    # Тест восстановления энергии
    char.restore_energy(25)
    assert char.curr_energy == 50, "Энергия должна быть восстановлена до максимума"
    print("✓ Восстановление энергии работает")
    
    # Тест эффектов
    char.add_effect("poison", 3)
    assert "poison" in char.status_effects, "Эффект не добавлен"
    char.update_effect()
    assert char.status_effects["poison"] == 2, "Длительность эффекта не уменьшилась"
    char.update_effect()
    char.update_effect()
    assert "poison" not in char.status_effects, "Эффект не исчез"
    print("✓ Система эффектов работает")
    
    print("\n✅ Все тесты механики персонажей пройдены!\n")


def test_heroes():
    """Тестирование конкретных героев"""
    print("=" * 50)
    print("ТЕСТ 3: Герои (Gambler и Priest)")
    print("=" * 50)
    
    # Создаем мок-врага
    class Enemy(Character):
        def unique_ability(self, targets):
            pass
    
    gambler = Gambler("Gambler", "fake.png", 0, 0)
    priest = Priest("Priest", "fake.png", 0, 0)
    enemy1 = Enemy("Enemy1", "fake.png", 0, 0, max_hp=100)
    enemy2 = Enemy("Enemy2", "fake.png", 0, 0, max_hp=100)
    
    # Тест базовой атаки Gambler
    initial_hp = enemy1.curr_hp
    damage = gambler.attack(enemy1)
    assert damage > 0, "Урон должен быть больше 0"
    assert enemy1.curr_hp < initial_hp, "HP врага должно уменьшиться"
    print(f"✓ Базовая атака Gambler работает (урон: {damage})")
    
    # Тест уникальной способности Gambler
    enemy1.curr_hp = 100
    enemy2.curr_hp = 100
    gambler.curr_energy = 60
    total_damage = gambler.unique_ability([enemy1, enemy2])
    assert total_damage > 0, "Урон должен быть нанесен"
    assert gambler.curr_energy == 30, "Энергия должна быть потрачена"
    print(f"✓ Уникальная способность Gambler работает (общий урон: {total_damage})")
    
    # Тест недостатка энергии
    gambler.curr_energy = 10
    result = gambler.unique_ability([enemy1, enemy2])
    assert result == False, "Не должно хватить энергии"
    print("✓ Проверка недостатка энергии у Gambler работает")
    
    # Тест базовой атаки Priest
    initial_hp = enemy1.curr_hp
    damage = priest.attack(enemy1)
    assert damage > 0, "Урон должен быть больше 0"
    assert enemy1.curr_hp < initial_hp, "HP врага должно уменьшиться"
    print(f"✓ Базовая атака Priest работает (урон: {damage})")
    
    # Тест лечащей способности Priest
    ally1 = Gambler("Ally", "fake.png", 0, 0, max_hp=100)
    ally2 = Priest("Ally2", "fake.png", 0, 0, max_hp=100)
    ally1.curr_hp = 50
    ally2.curr_hp = 60
    priest.curr_energy = 80
    
    total_healed = priest.unique_ability([ally1, ally2])
    assert total_healed > 0, "Должно быть восстановлено HP"
    assert ally1.curr_hp == 90, "Союзник 1 должен быть вылечен"
    assert ally2.curr_hp == 100, "Союзник 2 должен быть вылечен (с учетом максимума)"
    assert priest.curr_energy == 45, "Энергия должна быть потрачена"
    print(f"✓ Лечащая способность Priest работает (исцелено: {total_healed} HP)")
    
    # Тест что мертвых не лечим
    ally1.is_alive = False
    ally1.curr_hp = 0
    total_healed = priest.unique_ability([ally1])
    assert total_healed == 0, "Мертвые не должны лечиться"
    print("✓ Проверка, что мертвые не лечатся, работает")
    
    print("\n✅ Все тесты героев пройдены!\n")


def test_singleton_inventory():
    """Тестирование паттерна Singleton для инвентаря"""
    print("=" * 50)
    print("ТЕСТ 4: Паттерн Singleton")
    print("=" * 50)
    
    inv1 = InventoryState()
    inv2 = InventoryState()
    
    assert inv1 is inv2, "Должен быть один и тот же экземпляр"
    
    inv1.inventory.add_money(100)
    assert inv2.inventory.money == 100, "Изменения должны быть видны во всех ссылках"
    
    print("✓ Паттерн Singleton работает корректно")
    print("\n✅ Тест Singleton пройден!\n")


if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("ЗАПУСК ТЕСТОВ ГЕРОЕВ И ИНВЕНТАРЯ")
    print("=" * 50 + "\n")
    
    try:
        test_inventory()
        test_character_mechanics()
        test_heroes()
        test_singleton_inventory()
        
        print("=" * 50)
        print("🎉 ВСЕ ТЕСТЫ УСПЕШНО ПРОЙДЕНЫ! 🎉")
        print("=" * 50)
        
    except AssertionError as e:
        print(f"\n❌ ТЕСТ НЕ ПРОЙДЕН: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ ОШИБКА ПРИ ВЫПОЛНЕНИИ ТЕСТОВ: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

