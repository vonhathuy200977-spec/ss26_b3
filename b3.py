from abc import ABC, abstractmethod


class Champion(ABC):
    """Lớp trừu tượng đại diện cho một quân cờ cơ bản trong game."""

    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int):
        """Khởi tạo thuộc tính gốc của tướng. Xử lý bẫy dữ liệu chỉ số <= 0."""
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self) -> float:
        """Phương thức trừu tượng tính sát thương kỹ năng (Bắt buộc ghi đè)."""
        pass

    def get_combat_power(self) -> float:
        """Tính điểm chiến lực tổng hợp của quân cờ: HP + Skill Damage * 1.5."""
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        """Nạp chồng toán tử + để cộng dồn điểm chiến lực linh hoạt."""
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    def __radd__(self, other):
        """Hỗ trợ toán tử cộng đảo ngữ khi một số cộng với đối tượng Champion."""
        if isinstance(other, (int, float)):
            return other + self.get_combat_power()
        return NotImplemented

    def __gt__(self, other) -> bool:
        """Nạp chồng toán tử > để so sánh điểm chiến lực giữa 2 quân cờ."""
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()
        return NotImplemented


class Warrior(Champion):
    """Lớp cụ thể đại diện cho hệ tướng Chiến binh."""

    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, shield_bonus: int):
        """Khởi tạo Chiến binh kế thừa từ lớp cha và thêm thuộc tính giáp."""
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus if shield_bonus >= 0 else 0

    def calculate_skill_damage(self) -> float:
        """Sát thương kỹ năng Chiến binh = ATK * 2 + Giáp cộng thêm."""
        return (self.base_atk * 2) + self.shield_bonus


class Mage(Champion):
    """Lớp cụ thể đại diện cho hệ tướng Pháp sư."""

    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, ability_power: float):
        """Khởi tạo Pháp sư kế thừa từ lớp cha và thêm hệ số phép."""
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power if ability_power > 0 else 1.0

    def calculate_skill_damage(self) -> float:
        """Sát thương kỹ năng Pháp sư = ATK * Hệ số sức mạnh phép thuật."""
        return self.base_atk * self.ability_power


# ----------------------------------------------------------------------
# CLI INTERFACE & BUSINESS LOGIC FUNCTIONS
# ----------------------------------------------------------------------

def display_pool(champion_pool: dict) -> None:
    """Chức năng 1: Hiển thị danh sách toàn bộ bể tướng hiện có."""
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    print(
        f"{'Mã':<7} | {'Tên tướng':<18} | {'Hệ':<9} | {'HP':<5} "
        f"| {'ATK':<5} | {'Chỉ số riêng':<16} | {'Chiến lực'}"
    )
    print("-" * 85)
    
    for champ in champion_pool.values():
        class_name = champ.__class__.__name__
        if class_name == "Warrior":
            unique_stat = f"Armor: {champ.shield_bonus}"
        else:
            unique_stat = f"AP: {champ.ability_power}"
            
        print(
            f"{champ.champion_id:<7} | {champ.name:<18} | {class_name:<9} | "
            f"{champ.base_hp:<5} | {champ.base_atk:<5} | {unique_stat:<16} | "
            f"{champ.get_combat_power():.0f}"
        )
    print("-" * 85)


def create_champion(champion_pool: dict) -> None:
    """Chức năng 2: Cho phép người dùng nhập thông tin tạo tướng mới."""
    print("\n--- TẠO TƯỚNG MỚI ---")
    print("1. Hệ Chiến binh (Warrior)")
    print("2. Hệ Pháp sư (Mage)")
    sub_choice = input("Chọn hệ tướng (1-2): ").strip()
    
    if sub_choice not in ["1", "2"]:
        print("Lựa chọn hệ tướng không hợp lệ!")
        return

    c_id = input("Nhập mã tướng: ").strip().upper()
    if c_id in champion_pool:
        print(f"Lỗi: Mã tướng '{c_id}' đã tồn tại trong hệ thống!")
        return

    name = input("Nhập tên tướng: ").strip()
    
    try:
        hp = int(input("Nhập HP: "))
        atk = int(input("Nhập ATK: "))
        
        match sub_choice:
            case "1":
                armor = int(input("Nhập Armor: "))
                new_champ = Warrior(c_id, name, hp, atk, armor)
                champion_pool[c_id] = new_champ
                print(f"\nThêm tướng Warrior thành công!")
            case "2":
                ap = float(input("Nhập hệ số phép thuật (AP): "))
                new_champ = Mage(c_id, name, hp, atk, ap)
                champion_pool[c_id] = new_champ
                print(f"\nThêm tướng Mage thành công!")
                
        print(
            f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | "
            f"Chiến lực: {new_champ.get_combat_power():.0f}"
        )
    except ValueError:
        print("Lỗi định dạng dữ liệu! Vui lòng nhập số đối với các chỉ số.")


def compare_champions(champion_pool: dict) -> None:
    """Chức năng 3: So sánh sức mạnh chiến lực giữa 2 quân cờ."""
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
    id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
    id2 = input("Nhập mã tướng thứ hai: ").strip().upper()

    champ1 = champion_pool.get(id1)
    champ2 = champion_pool.get(id2)

    if not champ1:
        print(f"Mã tướng [{id1}] không hợp lệ, hủy thao tác!")
        return
    if not champ2:
        print(f"Mã tướng [{id2}] không hợp lệ, hủy thao tác!")
        return

    print("\nThông tin so sánh:")
    print(
        f"{champ1.champion_id} - {champ1.name} | "
        f"Hệ: {champ1.__class__.__name__} | Chiến lực: {champ1.get_combat_power():.0f}"
    )
    print(
        f"{champ2.champion_id} - {champ2.name} | "
        f"Hệ: {champ2.__class__.__name__} | Chiến lực: {champ2.get_combat_power():.0f}"
    )

    match champ1 > champ2:
        case True:
            print(f"\nKết quả: {champ1.champion_id} - {champ1.name} mạnh hơn.")
        case False:
            match champ2 > champ1:
                case True:
                    print(f"\nKết quả: {champ2.champion_id} - {champ2.name} mạnh hơn.")
                case False:
                    print("\nKết quả: Hai quân cờ có chiến lực cân bằng.")


def calculate_team_power(champion_pool: dict) -> None:
    """Chức năng 4: Tính tổng điểm chiến lực đội hình dựa trên nạp chồng toán tử +."""
    print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
    raw_input = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ")
    id_list = [token.strip().upper() for token in raw_input.split(",") if token.strip()]

    if not id_list:
        print("Danh sách nhập vào trống!")
        return

    print("\nDanh sách đội hình:")
    team_champions = []
    index = 1
    
    for c_id in id_list:
        champ = champion_pool.get(c_id)
        if champ:
            print(f"{index}. {champ.champion_id} - {champ.name} | Chiến lực: {champ.get_combat_power():.0f}")
            team_champions.append(champ)
            index += 1
        else:
            print(f"Mã tướng [{c_id}] không hợp lệ, bỏ qua!")

    if not team_champions:
        print("Không có quân cờ hợp lệ nào trong đội hình để tính toán.")
        return

    # Sử dụng toán tử cộng tích lũy, kích hoạt __add__ và __radd__ nâng nạp chồng
    total_power = sum(team_champions)
    print(f"\nTổng chiến lực đội hình: {total_power:.0f}")


def main():
    """Hàm khởi chạy vòng lặp CLI chính điều hướng ứng dụng."""
    # Khởi tạo bể tướng mặc định ban đầu
    champion_pool = {
        "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
        "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
        "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 1.2),
    }

    while True:
        print("\n========== RIKKEI RPG - AUTO-BATTLER ==========")
        print("1. Hiển thị bể tướng hiện có")
        print("2. Thêm quân cờ mới")
        print("3. So sánh 2 quân cờ")
        print("4. Tính tổng chiến lực Đội Hình Ra Sân")
        print("5. Thoát chương trình")
        print("===============================================")
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                display_pool(champion_pool)
            case "2":
                create_champion(champion_pool)
            case "3":
                compare_champions(champion_pool)
            case "4":
                calculate_team_power(champion_pool)
            case "5":
                print("\nCảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
                break
            case _:
                print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()