import random

# ==========================
# Entity definitions
# ==========================
class Player:
    def __init__(self, name="Hero"):
        self.name = name
        self.hp = 20
        self.attack = 5
        self.defense = 2
        self.x, self.y = 0, 0  # start

    def is_alive(self):
        return self.hp > 0


class Monster:
    def __init__(self, name, hp, attack, defense, x, y):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.defense = defense
        self.x = x
        self.y = y

    def is_alive(self):
        return self.hp > 0


class Dungeon:
    def __init__(self, size=10):
        self.size = size
        self.exit = (size - 1, size - 1)
        self.monsters = []
        self.generate_monsters()

    def generate_monsters(self):
        for _ in range(8):  # số lượng quái
            x, y = random.randint(0, self.size - 1), random.randint(0, self.size - 1)
            if (x, y) in [(0, 0), self.exit]:
                continue
            self.monsters.append(Monster("Goblin", 10, 3, 1, x, y))

    def get_monster_at(self, x, y):
        for m in self.monsters:
            if m.x == x and m.y == y and m.is_alive():
                return m
        return None

    def render(self, player):
        print("\n=== Dungeon Map ===")
        for y in range(self.size):
            row = ""
            for x in range(self.size):
                if (x, y) == (player.x, player.y):
                    row += " P "  # player
                elif (x, y) == self.exit:
                    row += " E "  # exit
                else:
                    m = self.get_monster_at(x, y)
                    if m:
                        row += " M "  # monster
                    else:
                        row += " . "  # empty
            print(row)
        print("===================\n")


# ==========================
# Game loop
# ==========================
def combat(player, monster):
    print(f"⚔️ Encounter! A {monster.name} appears!")
    while player.is_alive() and monster.is_alive():
        dmg_to_monster = max(0, player.attack - monster.defense)
        dmg_to_player = max(0, monster.attack - player.defense)

        monster.hp -= dmg_to_monster
        player.hp -= dmg_to_player

        print(f"You hit {monster.name} for {dmg_to_monster} dmg. ({monster.hp} HP left)")
        print(f"{monster.name} hits you for {dmg_to_player} dmg. ({player.hp} HP left)")

    if player.is_alive():
        print(f"🎉 You defeated the {monster.name}!")
    else:
        print("💀 You have been slain...")


def print_status(player, dungeon):
    print(f"🧙 {player.name} HP: {player.hp}")
    print(f"📍 Position: ({player.x}, {player.y})")
    if (player.x, player.y) == dungeon.exit:
        print("You found the exit! You win!")
        return True
    return False


def main():
    dungeon = Dungeon(size=10)
    player = Player()

    print("=== Dungeon Escape ===")
    print("Controls: w=up, s=down, a=left, d=right, q=quit")

    while player.is_alive():
        dungeon.render(player)  # In bản đồ
        if print_status(player, dungeon):
            break

        cmd = input("👉 Move: ").strip().lower()
        if cmd == "q":
            print("Bye!")
            break

        if cmd == "w" and player.y > 0:
            player.y -= 1
        elif cmd == "s" and player.y < dungeon.size - 1:
            player.y += 1
        elif cmd == "a" and player.x > 0:
            player.x -= 1
        elif cmd == "d" and player.x < dungeon.size - 1:
            player.x += 1

        # check monster
        monster = dungeon.get_monster_at(player.x, player.y)
        if monster:
            combat(player, monster)
            if not player.is_alive():
                break


if __name__ == "__main__":
    main()
