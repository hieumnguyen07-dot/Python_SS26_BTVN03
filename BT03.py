from abc import ABC, abstractmethod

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
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()

    def __add__(self, other):
        val = other.get_combat_power() if isinstance(other, Champion) else other
        return self.get_combat_power() + val

    def __radd__(self, other):
        return self.get_combat_power() + other

    def __str__(self):
        return f"{self.champion_id} - {self.name}"

class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus
    
    def calculate_skill_damage(self):
        return (self.base_atk * 2) + self.shield_bonus

    def get_details(self):
        return f"Warrior  | HP: {self.base_hp} | ATK: {self.base_atk} | Armor: {self.shield_bonus}"

class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power

    def get_details(self):
        return f"Mage     | HP: {self.base_hp} | ATK: {self.base_atk} | Mana: {self.ability_power}"

class GameSystem:
    def __init__(self):
        self.champion_pool = {
            "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
            "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
            "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 250)
        }

    def display_pool(self):
        print("------------------------------------------------------------------------------------------------------")
        print("                                DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG                                      ")
        print("------------------------------------------------------------------------------------------------------")
        print(f"{'Mã':<7} | {'Tên tướng':<18} | {'Hệ':<9} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<15} | Chiến lực")
        print("------------------------------------------------------------------------------------------------------")
        for ch in self.champion_pool.values():
            stats = ch.shield_bonus if isinstance(ch, Warrior) else ch.ability_power
            print(f"{ch.champion_id:<7} | {ch.name:<18} | {type(ch).__name__:<9} | {ch.base_hp:<5} | {ch.base_atk:<5} | {'Armor/Mana:':<12} {stats:<4} | {ch.get_combat_power():.0f}")

    def add_champion(self):
        try:
            c_id = input("Nhập mã tướng: ")
            if c_id in self.champion_pool:
                print("Lỗi: Mã tướng đã tồn tại!")
                return
            
            ctype = input("Chọn Hệ (1 - Warrior, 2 - Mage): ")
            name = input("Nhập tên tướng: ")
            hp = int(input("Nhập HP: "))
            atk = int(input("Nhập ATK: "))
            
            if ctype == "1":
                armor = int(input("Nhập Armor: "))
                new_ch = Warrior(c_id, name, hp, atk, armor)
            else:
                mana = float(input("Nhập Mana: "))
                new_ch = Mage(c_id, name, hp, atk, mana)
            
            self.champion_pool[c_id] = new_ch
            print(f"Thêm tướng thành công! Chiến lực: {new_ch.get_combat_power():.0f}")
        except ValueError:
            print("Lỗi: Dữ liệu nhập không hợp lệ!")

    def compare_champions(self):
        id1 = input("Nhập mã tướng thứ nhất: ")
        id2 = input("Nhập mã tướng thứ hai: ")
        
        c1 = self.champion_pool.get(id1)
        c2 = self.champion_pool.get(id2)
        
        if not c1 or not c2:
            print("Lỗi: Một trong hai mã không tồn tại!")
            return
            
        print(f"Kết quả: {c1.name if c1 > c2 else c2.name} mạnh hơn!")

    def calc_squad_power(self):
        ids = input("Nhập danh sách mã tướng (cách nhau bằng phẩy): ").split(',')
        total = 0
        for i in ids:
            i = i.strip()
            if i in self.champion_pool:
                total += self.champion_pool[i]
                print(f"Added {i}...")
            else:
                print(f"Mã tướng {i} không hợp lệ, bỏ qua!")
        print(f"Tổng chiến lực đội hình: {total:.0f}")


def main():
    game = GameSystem()
    while True:
        print("-----------------------------------------------------")
        print("|          RIKKEI RPG AUTO-BATTLER MANAGER          |")
        print("-----------------------------------------------------")
        print("| 1. Hiển thị bể tướng                              |")
        print("| 2. Thêm quân cờ mới                               |")
        print("| 3. So sánh 2 quân cờ                              |")
        print("| 4. Tính tổng chiến lực Đội Hình Ra Sân            |")
        print("| 5. Thoát chương trình                             |")
        print("-----------------------------------------------------")

        choice = input("Chọn chức năng: ")
        if choice == "1": 
            game.display_pool()
        elif choice == "2": 
            game.add_champion()
        elif choice == "3": 
            game.compare_champions()
        elif choice == "4": 
            game.calc_squad_power()
        elif choice == "5": 
            print("Cảm ơn bạn đã sử dụng Rikkei RPG!")
            break

if __name__ == "__main__":
    main()