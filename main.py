from abc import ABC, abstractmethod


# ==========================
# ABSTRACT CLASS
# ==========================
class BaseCharacter(ABC):
    def __init__(self, base_hp):
        self.__base_hp = base_hp

    @property
    def base_hp(self):
        return self.__base_hp

    @abstractmethod
    def attack_enemy(self):
        pass

    def __add__(self, other):
        if isinstance(other, BaseCharacter):
            return self.base_hp + other.base_hp
        raise TypeError("Can only add BaseCharacter objects.")


# ==========================
# INDEPENDENT SUPPORT CLASS
# ==========================
class MagicalStance:
    def attack_enemy(self):
        return 150.0


# ==========================
# WARRIOR
# ==========================
class Warrior(BaseCharacter):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp)
        self.strength = strength

    def attack_enemy(self):
        return self.strength * 2.5


# ==========================
# SPELLBLADE
# ==========================
class Spellblade(Warrior, MagicalStance):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp, strength)

    def attack_enemy(self):
        physical_damage = Warrior.attack_enemy(self)
        magical_damage = MagicalStance.attack_enemy(self)
        return physical_damage + magical_damage


# ==========================
# ENVIRONMENT (DUCK TYPING)
# ==========================
class VolcanoZone:
    def activate_buff(self, character):
        print(
            f"[Volcano Zone Effect]: Sức nóng dung nham kích hoạt! "
            f"Gia tăng +20% sát thương cho {character.__class__.__name__}!"
        )


# ==========================
# GLOBAL FUNCTION
# ==========================
def apply_battleground_effect(environment, character):
    environment.activate_buff(character)


# ==========================
# MAIN MENU
# ==========================
def main():
    current_hero = None

    while True:
        print("\n═══ RPG GAME CORE MENU ═══")
        print("1. Khởi tạo Ma kiếm sĩ Spellblade & Xem cấu trúc MRO")
        print("2. Ra lệnh tấn công & Kích hoạt chiến trường (Duck Typing)")
        print("0. Thoát")

        choice = input("Chọn chức năng (0-2): ").strip()

        match (choice):
            case 1:

                print("\n--- KHỞI TẠO MA KIẾM SĨ SPELLBLADE ---")

                try:
                    hp = int(input("Nhập lượng máu cơ bản (HP): "))
                    strength = int(input("Nhập chỉ số sức mạnh (Strength): "))

                    current_hero = Spellblade(hp, strength)

                    print(
                        "\n[Thành công]: Khởi tạo nhân vật Spellblade thành công!"
                    )

                    mro_result = " -> ".join(
                        cls.__name__ for cls in Spellblade.__mro__
                    )

                    print(f"[MRO Architecture]: {mro_result}")

                    total_hp = current_hero + current_hero
                    print(
                        f"[Overloading __add__]: Tổng HP tích lũy khi gộp đội hình: {total_hp}"
                )

                except ValueError:
                    print("Dữ liệu không hợp lệ!")

            case 2:
                print("\n--- THIẾT KẾ GIAO TRANH & DUCK TYPING ---")

                if current_hero is None:
                    print("[Lỗi]: Hãy khởi tạo Spellblade trước!")
                    continue

                damage = current_hero.attack_enemy()

                print(
                    f"[Đa hình] Spellblade vung kiếm ma thuật gây tổng sát thương: {damage} DMG"
                )

                battlefield = VolcanoZone()

                print(
                    "[Duck Typing]: Xác thực môi trường trận đấu thành công!"
                )

                apply_battleground_effect(
                    battlefield,
                    current_hero
                )

            case 0:
                print("Thoát chương trình...")
                break

if __name__ == "__main__":
    main()