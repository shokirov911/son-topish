import random


def play_game(min_num: int = 1, max_num: int = 100, max_attempts: int = 7) -> None:
    secret_number = random.randint(min_num, max_num)
    attempts = 0

    print(f"\n=== Son topish o'yini ({min_num} dan {max_num} gacha) ===")
    print(f"Sizda {max_attempts} ta urinish bor. Omad!\n")

    while attempts < max_attempts:
        remaining = max_attempts - attempts
        raw_input = input(f"[{remaining} urinish qoldi] Son kiriting: ").strip()

        try:
            guess = int(raw_input)
        except ValueError:
            print("Iltimos, faqat butun son kiriting!\n")
            continue

        if guess < min_num or guess > max_num:
            print(f"Son {min_num} va {max_num} oralig'ida bo'lishi kerak!\n")
            continue

        attempts += 1

        if guess == secret_number:
            print(f"\nTabriklaymiz! {secret_number} sonini {attempts} urinishda topdingiz!")
            return
        elif guess < secret_number:
            print("Yashirin son KATTAROQ.\n")
        else:
            print("Yashirin son KICHIKROQ.\n")

    print(f"\nUrinishlar tugadi! Yashirin son {secret_number} edi.")


def main() -> None:
    while True:
        play_game()
        again = input("\nYana o'ynaysizmi? (h/y): ").strip().lower()
        if again not in ("h", "ha", "y", "yes"):
            print("O'yin uchun rahmat! Xayr.")
            break


if __name__ == "__main__":
    main()
