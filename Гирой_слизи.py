from random import randint

class Entity:
    def __init__(self, name, hp, attack, protection, weapon_damage):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.protection = protection
        self.weapon_damage = weapon_damage
        self.state = "Жив"

    def attacking(self):
        return self.attack + self.weapon_damage

    def damage(self, damage):
        if (self.hp > damage) and damage >= self.protection:
            self.hp -= damage - self.protection
            self.state = "Жив"
            return self.state
        elif (self.hp > damage) and damage < self.protection:
            self.state = "Жив"
            return self.state
        else:
            self.state = "Смерть"
            return self.state

    def check_state(self):
        if self.state == "Жив":
            return True
        else:
            return False

    def change_state(self, new_state):
        self.state = new_state

    def get_info(self):
        return (f"Имя - {self.name},\n"
                f"Здоровье - {self.hp},\n"
                f"Урон - {self.attack + self.weapon_damage},\n"
                f"Защита - {self.protection}")

    def heal(self, dop_hp):
        self.hp += dop_hp


class Place:
    def __init__(self, harding, type_of_place, name, monsters):
        self.hard = harding
        self.name = name
        self.type = type_of_place
        self.monsters = monsters

    def get_info(self):
        return (f"Сложность - {self.hard},\n"
                f"Название - {self.name},\n"
                f"Тип - {self.type},\n"
                f"Монстры по близости:{self.monsters}")


class Player(Entity):
    def __init__(self, name, hp, attack, protection, weapon_damage, type_of_weapon, armor, class_of_player, lvl, items):
        super().__init__(name, hp, attack, protection, weapon_damage)
        self.weapon = type_of_weapon
        self.armor = armor
        self.class_of_player = class_of_player
        self.lvl = lvl
        self.items = items

    def get_info(self):
        base_info = super().get_info()
        return (f"{base_info},\n"
                f"Класс - {self.class_of_player},\n"
                f"Броня - {self.armor},\n"
                f"Оружие - {self.weapon},\n"
                f"Уровень - {self.lvl}")

    def using_item(self):
        for i in self.items:
            print(i, end=',')

        name_of_item = input("Какой придмет использовать: ").lower()
        self.items.remove(name_of_item)

        self.heal((self.items.index(name_of_item)+1)*2)




class Monster(Entity):
    def __init__(self, name, hp, attack, protection, weapon_damage, type_of_monster, place):
        super().__init__(name, hp, attack, protection, weapon_damage)
        self.type = type_of_monster
        self.place = place

    def get_info(self):
        base_info = super().get_info()
        return (f"{base_info},\n"
                f"Тип - {self.type}")

    def loot(self, loot1, loot2, gold):
        if not(self.check_state()):
            if self.type == "Босс":
                return [loot1, loot2, gold]
            elif self.type == "Моб":
                return [loot1, gold]
            else:
                return [gold]


def fight(player, monstr):
    print(monstr.get_info())
    print("")
    print(player.get_info())
    while monstr.check_state() and player.check_state():
        answer = input("Ваше действие(атаковать; предмет):").lower()

        if answer == "предмет":
            monstr.damage(player.using_item())
        else:
            monstr.damage(player.attacking())

        monstr_answer = randint(1, 4)

        if monstr_answer == 4:
            monstr.heal(20)
        else:
            player.damage(monstr.attacking())

        print(monstr.get_info())
        print("")
        print(player.get_info())


items = ["яблоко", "хлеб", "пирог", "мясо"]

type_weapon = None


name_carecter = input("Введите имя героя: ")
classes = input("Введите класс героя(маг, воин): ").lower()

if classes == "маг":
    type_weapon = "Посох"
else:
    type_weapon = "Меч"

hero = Player(name_carecter, 100, 5, 4, 7, type_weapon, "Нагрудник", classes, "1", items)
vilage = Place("Легко", "Начало", "Деревня путишествий", ["Слизь", "Мишень", "Воришка"])
slime1 = Monster("Слизь", 5, 1, 1, 3, "", "Деревня")

print(hero.get_info())
print("")
print(vilage.get_info())