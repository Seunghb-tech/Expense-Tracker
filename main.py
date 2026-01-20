from expense_manager import ExpenseManager


def print_menu():
    """메뉴를 출력합니다."""
    print("\n" + "="*50)
    print("         가계부 관리 시스템")
    print("="*50)
    print("1. 지출 추가")
    print("2. 모든 지출 보기")
    print("3. 총 지출액 보기")
    print("4. 카테고리별 지출 보기")
    print("5. 저장")
    print("0. 종료")
    print("="*50)


def get_expense_input():
    """사용자로부터 지출 정보를 입력받습니다."""
    try:
        amount = float(input("금액을 입력하세요: "))
        if amount <= 0:
            print("✗ 금액은 0보다 커야 합니다.")
            return None
    except ValueError:
        print("✗ 올바른 금액을 입력해주세요.")
        return None

    category = input("카테고리를 입력하세요 (예: 식비, 교통비, 주거비, 여가 등): ").strip()
    if not category:
        print("✗ 카테고리를 입력해주세요.")
        return None

    description = input("설명을 입력하세요: ").strip()
    if not description:
        print("✗ 설명을 입력해주세요.")
        return None

    return amount, category, description


def main():
    """메인 함수"""
    manager = ExpenseManager()

    while True:
        print_menu()
        choice = input("\n선택하세요: ").strip()

        if choice == '1':
            print("\n=== 지출 추가 ===")
            result = get_expense_input()
            if result:
                amount, category, description = result
                manager.add_expense(amount, category, description)

        elif choice == '2':
            manager.view_all_expenses()

        elif choice == '3':
            manager.view_total()

        elif choice == '4':
            manager.view_by_category()

        elif choice == '5':
            manager.save_expenses()

        elif choice == '0':
            print("\n저장하시겠습니까? (y/n): ", end='')
            save_choice = input().strip().lower()
            if save_choice == 'y':
                manager.save_expenses()
            print("\n프로그램을 종료합니다. 안녕히 가세요!\n")
            break

        else:
            print("\n✗ 올바른 메뉴 번호를 선택해주세요.")


if __name__ == "__main__":
    main()
