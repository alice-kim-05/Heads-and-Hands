import random


class Creatures:

    @staticmethod
    def hit(attacking, defending):
        print(f'\n{attacking.__repr__()} АТТАКУЕТ {defending.__repr__()}')
        N = max(1, attacking.attack - defending.defence + 1)
        success = False
        for i in range(0, N+1):
            dice = random.randint(1, 6)
            if dice >= 5:
                success = True
        if success:
            damage_force = random.randint(1, attacking.damage)
            print(f'{attacking.__repr__()} наносит урон:{damage_force}')
            if damage_force > defending.health:
                defending.health = 0
            else:
                defending.health -= damage_force
            print(f'Здоровье {defending.__repr__()} - {defending.health}')
            print(f'Здоровье {attacking.__repr__()} - {attacking.health}')
        else:
            print(f'{attacking.__repr__()} промахнулся(')

    def __init__(self, attack, defence, health, damage):
        self.attack = attack
        self.defence = defence
        self.health = health
        self.damage = damage

    @property
    def attack(self):
        return self.__attack

    @attack.setter
    def attack(self, value):
        if 1 <= value <= 30:
            self.__attack = value
        else:
            raise ValueError(f'Атака должна быть в диапазоне 1-30, получено: {value}')

    @property
    def defence(self):
        return self.__defence

    @defence.setter
    def defence(self, value):
        if 1 <= value <= 30:
            self.__defence = value
        else:
            raise ValueError(f'Защита должна быть в диапазоне 1-30, получено: {value}')

    @property
    def health(self):
        return self.__health

    @health.setter
    def health(self, value):
        if 0 <= value:
            self.__health = value
        else:
            raise ValueError(f'Здоровье должно быть не меньше нуля, получено: {value}')

    @property
    def damage(self):
        return self.__damage

    @damage.setter
    def damage(self, value):
        if 0 <= value <= self.health:
            self.__damage = value
        else:
            raise ValueError(f'Урон должен быть в диапазоне от нуля до параметра Здоровья, получено: {value}')

    def __str__(self):
        return f'Атака: {self.attack} Защита: {self.defence} Здоровье: {self.health} Урон: {self.damage}'


class Monsters(Creatures):
    def __init__(self, attack, defence, health, damage):
        super().__init__(attack, defence, health, damage)

    def __str__(self):
        return f'--------------------МОНСТР-------------------\n{super().__str__()}'

    def __repr__(self):
        return f'Монстр'


class Player(Creatures):
    def __init__(self, attack, defence, health, damage):
        super().__init__(attack, defence, health, damage)
        self.max_health = health

    def get_cured(self):
        self.health = 0.3 * self.max_health + self.health
        if self.health > self.max_health:
            self.health = self.max_health

    def __str__(self):
        return f'--------------------ИГРОК--------------------\n{super().__str__()}'

    def __repr__(self):
        return f'Игрок'


def main():
    kol_round = 1
    kol_healing = 0
    print(f'----------------ИГРА НАЧАЛАСЬ----------------\n')
    try:
        player = Player(random.randint(0, 35), random.randint(0, 35), random.randint(1, 50),
                        random.randint(1, 50))
        monster = Monsters(random.randint(0, 35), random.randint(0, 35), random.randint(1, 50),
                           random.randint(1, 50))
    except ValueError as e:
        print(f'уууууупс...\nОшибка в создании существ. Начните игру заново, возможно понадобится больше попыток\n{e}')
        return
    print(player)
    print(monster)
    while player.health > 0 and monster.health > 0:
        print(f'\n\n------------------РАУНД--{kol_round}------------------')
        if player.health <= monster.health:
            Creatures.hit(player, monster)
            if monster.health > 0:
                Creatures.hit(monster, player)
        else:
            Creatures.hit(monster, player)
            if player.health > 0:
                Creatures.hit(player, monster)
        if player.health > 0 and kol_healing < 4 and monster.health > 0:
            answer = input(f'Вы хотите исцелить себя? У вас осталось {4 - kol_healing} исцелений. Ответ да/нет\n')
            if answer == 'Да' or answer == 'да':
                player.get_cured()
                print(f'Здоровье Игрока {player.health}')
                kol_healing += 1
        else:
            print(f'Игрок уже не может исцелить себя')
        kol_round += 1
    print(f'\n\n----------------БОЙ ЗАКОНЧЕН!----------------')
    if player.health > 0:
        print(f'ПОБЕДИЛ ИГРОК! Осталось здоровья: {player.health}')
    else:
        print(f'ПОБЕДИЛ МОНСТР! Осталось здоровья: {monster.health}')


if __name__ == '__main__':
    main()
