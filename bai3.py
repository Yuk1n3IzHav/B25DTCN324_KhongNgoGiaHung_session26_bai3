from abc import ABC, abstractmethod
from tabulate import tabulate


class Champion(ABC):
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return self.base_hp + self.calculate_skill_damage() * 1.5

    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        if isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    def __radd__(self, other):
        if isinstance(other, (int, float)):
            return other + self.get_combat_power()
        return NotImplemented

    def __gt__(self, other):
        if not isinstance(other, Champion):
            return NotImplemented
        return self.get_combat_power() > other.get_combat_power()


class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power


champion_pool = [
    Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    Mage("MAG01", "Rikkei Wizard", 800, 500, 2.0)
]


while True:
    print("\n========== RIKKEI RPG - AUTO BATTLER MANAGER ==========")
    print("1. Hiển thị bể tướng")
    print("2. Thêm quân cờ mới")
    print("3. So sánh 2 quân cờ")
    print("4. Tính tổng chiến lực đội hình")
    print("5. Thoát chương trình")
    print("======================================================")

    choice = input("Chọn chức năng (1-5): ")

    match choice:
        case "1":
            print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")

            data = []

            for champion in champion_pool:
                if isinstance(champion, Warrior):
                    champion_type = "Warrior"
                    special_stat = f"Armor: {champion.shield_bonus}"
                else:
                    champion_type = "Mage"
                    special_stat = f"AP: {champion.ability_power}"

                data.append([
                    champion.champion_id,
                    champion.name,
                    champion_type,
                    champion.base_hp,
                    champion.base_atk,
                    special_stat,
                    round(champion.get_combat_power(), 2)
                ])

            print(tabulate(
                data,
                headers=[
                    "Mã",
                    "Tên tướng",
                    "Hệ",
                    "HP",
                    "ATK",
                    "Chỉ số riêng",
                    "Chiến lực"
                ],
                tablefmt="grid"
            ))

        case "2":
            print("\n--- THÊM QUÂN CỜ MỚI ---")
            print("1. Warrior")
            print("2. Mage")

            champion_type = input("Chọn hệ (1-2): ")

            new_id = input("Nhập mã tướng: ").strip().upper()

            duplicate = any(
                champion.champion_id == new_id
                for champion in champion_pool
            )

            if duplicate:
                print("Lỗi: Mã tướng đã tồn tại!")
                continue

            name = input("Nhập tên tướng: ")

            while True:
                try:
                    hp = int(input("Nhập HP: "))
                    break
                except ValueError:
                    print("HP phải là số nguyên!")

            while True:
                try:
                    atk = int(input("Nhập ATK: "))
                    break
                except ValueError:
                    print("ATK phải là số nguyên!")

            match champion_type:
                case "1":
                    while True:
                        try:
                            armor = int(input("Nhập Armor: "))
                            break
                        except ValueError:
                            print("Armor phải là số nguyên!")

                    champion = Warrior(
                        new_id,
                        name,
                        hp,
                        atk,
                        armor
                    )

                case "2":
                    while True:
                        try:
                            ap = float(input("Nhập Ability Power: "))
                            break
                        except ValueError:
                            print("Ability Power phải là số!")

                    champion = Mage(
                        new_id,
                        name,
                        hp,
                        atk,
                        ap
                    )

                case _:
                    print("Hệ không hợp lệ!")
                    continue

            champion_pool.append(champion)

            print("\nThêm tướng thành công!")
            print(
                f"Mã: {champion.champion_id} | "
                f"Tên: {champion.name} | "
                f"Chiến lực: {champion.get_combat_power():.2f}"
            )

        case "3":
            print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")

            id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
            id2 = input("Nhập mã tướng thứ hai: ").strip().upper()

            champion1 = next(
                (champion for champion in champion_pool
                 if champion.champion_id == id1),
                None
            )

            champion2 = next(
                (champion for champion in champion_pool
                 if champion.champion_id == id2),
                None
            )

            if champion1 is None:
                print(f"Mã tướng {id1} không hợp lệ!")
                continue

            if champion2 is None:
                print(f"Mã tướng {id2} không hợp lệ!")
                continue

            type1 = champion1.__class__.__name__
            type2 = champion2.__class__.__name__

            print("\nThông tin so sánh:")
            print(
                f"{champion1.champion_id} - {champion1.name} | "
                f"Hệ: {type1} | "
                f"Chiến lực: {champion1.get_combat_power():.2f}"
            )

            print(
                f"{champion2.champion_id} - {champion2.name} | "
                f"Hệ: {type2} | "
                f"Chiến lực: {champion2.get_combat_power():.2f}"
            )

            if champion1 > champion2:
                print(
                    f"\nKết quả: {champion1.champion_id} - "
                    f"{champion1.name} mạnh hơn "
                    f"{champion2.champion_id} - {champion2.name}."
                )
            elif champion2 > champion1:
                print(
                    f"\nKết quả: {champion2.champion_id} - "
                    f"{champion2.name} mạnh hơn "
                    f"{champion1.champion_id} - {champion1.name}."
                )
            else:
                print("\nHai quân cờ có chiến lực ngang nhau.")

        case "4":
            print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH ---")

            ids = input(
                "Nhập danh sách mã tướng (cách nhau bằng dấu phẩy): "
            )

            ids = [champion_id.strip().upper() for champion_id in ids.split(",")]

            team = []

            for champion_id in ids:
                champion = next(
                    (c for c in champion_pool
                     if c.champion_id == champion_id),
                    None
                )

                if champion is None:
                    print(
                        f"Mã tướng {champion_id} "
                        f"không hợp lệ, bỏ qua!"
                    )
                    continue

                team.append(champion)

            if not team:
                print("Không có tướng hợp lệ trong đội hình!")
                continue

            print("\nDanh sách đội hình:")

            for index, champion in enumerate(team, start=1):
                print(
                    f"{index}. "
                    f"{champion.champion_id} - "
                    f"{champion.name} | "
                    f"Chiến lực: "
                    f"{champion.get_combat_power():.2f}"
                )

            total_power = 0

            for champion in team:
                total_power += champion

            print(f"\nTổng chiến lực đội hình: {total_power:.2f}")

        case "5":
            print(
                "\nCảm ơn bạn đã sử dụng "
                "Rikkei RPG - Auto-Battler Manager!"
            )
            break

        case _:
            print("Lựa chọn không hợp lệ!")
