"""
Expense Manager Module

이 모듈은 개인 지출 내역을 관리하는 기능을 제공합니다.
"""

import json
from datetime import datetime
from typing import List, Dict, Optional
from collections import defaultdict


# 상수 정의
DEFAULT_FILENAME = "expenses.json"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
ENCODING = "utf-8"
JSON_INDENT = 2

# 테이블 포맷 상수
TABLE_WIDTH_FULL = 80
TABLE_WIDTH_CATEGORY = 50
COLUMN_ID_WIDTH = 5
COLUMN_DATE_WIDTH = 20
COLUMN_CATEGORY_WIDTH = 15
COLUMN_AMOUNT_WIDTH = 12
COLUMN_DESCRIPTION_WIDTH = 25
COLUMN_CATEGORY_NAME_WIDTH = 20
COLUMN_CATEGORY_AMOUNT_WIDTH = 20

# 메시지 템플릿
MSG_NO_EXPENSES = "\n아직 등록된 지출 내역이 없습니다."
MSG_EXPENSE_ADDED = "✓ 지출이 추가되었습니다: {amount}원 - {category}"
MSG_SAVED = "✓ 데이터가 '{filename}' 파일에 저장되었습니다."
MSG_LOADED = "✓ '{filename}' 파일에서 {count}개의 지출 내역을 불러왔습니다."
MSG_NEW_START = "새로운 지출 관리를 시작합니다."
MSG_INVALID_FORMAT = "✗ 파일 형식이 올바르지 않습니다. 새로 시작합니다."
MSG_SAVE_ERROR = "✗ 저장 중 오류가 발생했습니다: {error}"
MSG_LOAD_ERROR = "✗ 파일 읽기 중 오류가 발생했습니다: {error}"


class ExpenseManager:
    """
    지출 내역을 관리하는 클래스입니다.

    Attributes:
        filename (str): 지출 데이터를 저장할 파일명
        expenses (List[Dict]): 지출 내역 리스트
    """

    def __init__(self, filename: str = DEFAULT_FILENAME) -> None:
        """
        ExpenseManager를 초기화합니다.

        Args:
            filename: 지출 데이터를 저장할 파일명 (기본값: "expenses.json")
        """
        self.filename = filename
        self.expenses: List[Dict] = []
        self.load_expenses()

    def _generate_next_id(self) -> int:
        """
        다음 지출 ID를 생성합니다.

        Returns:
            int: 다음에 사용할 고유 ID
        """
        if not self.expenses:
            return 1
        return max(expense['id'] for expense in self.expenses) + 1

    def _validate_expense_data(self, amount: float, category: str, description: str) -> None:
        """
        지출 데이터의 유효성을 검사합니다.

        Args:
            amount: 지출 금액
            category: 지출 카테고리
            description: 지출 설명

        Raises:
            ValueError: 유효하지 않은 데이터가 입력된 경우
        """
        if amount <= 0:
            raise ValueError("금액은 0보다 커야 합니다.")
        if not category or not category.strip():
            raise ValueError("카테고리는 비어있을 수 없습니다.")
        if not description or not description.strip():
            raise ValueError("설명은 비어있을 수 없습니다.")

    def _create_expense_entry(self, amount: float, category: str, description: str) -> Dict:
        """
        지출 항목을 생성합니다.

        Args:
            amount: 지출 금액
            category: 지출 카테고리
            description: 지출 설명

        Returns:
            Dict: 생성된 지출 항목
        """
        return {
            "id": self._generate_next_id(),
            "amount": amount,
            "category": category.strip(),
            "description": description.strip(),
            "date": datetime.now().strftime(DATE_FORMAT)
        }

    def add_expense(self, amount: float, category: str, description: str) -> None:
        """
        새로운 지출 내역을 추가합니다.

        Args:
            amount: 지출 금액
            category: 지출 카테고리
            description: 지출 설명

        Raises:
            ValueError: 유효하지 않은 데이터가 입력된 경우
        """
        self._validate_expense_data(amount, category, description)
        expense = self._create_expense_entry(amount, category, description)
        self.expenses.append(expense)
        print(MSG_EXPENSE_ADDED.format(amount=amount, category=category))

    def _has_expenses(self) -> bool:
        """
        지출 내역이 존재하는지 확인합니다.

        Returns:
            bool: 지출 내역이 있으면 True, 없으면 False
        """
        return len(self.expenses) > 0

    def _print_no_expenses_message(self) -> None:
        """지출 내역이 없을 때 메시지를 출력합니다."""
        print(MSG_NO_EXPENSES)

    def _print_table_separator(self, width: int) -> None:
        """
        테이블 구분선을 출력합니다.

        Args:
            width: 구분선의 너비
        """
        print("=" * width)

    def _print_expense_table_header(self) -> None:
        """지출 내역 테이블의 헤더를 출력합니다."""
        print()
        self._print_table_separator(TABLE_WIDTH_FULL)
        print(f"{'ID':<{COLUMN_ID_WIDTH}} "
              f"{'날짜':<{COLUMN_DATE_WIDTH}} "
              f"{'카테고리':<{COLUMN_CATEGORY_WIDTH}} "
              f"{'금액':<{COLUMN_AMOUNT_WIDTH}} "
              f"{'설명':<{COLUMN_DESCRIPTION_WIDTH}}")
        self._print_table_separator(TABLE_WIDTH_FULL)

    def _print_expense_row(self, expense: Dict) -> None:
        """
        지출 내역 한 행을 출력합니다.

        Args:
            expense: 출력할 지출 항목
        """
        print(f"{expense['id']:<{COLUMN_ID_WIDTH}} "
              f"{expense['date']:<{COLUMN_DATE_WIDTH}} "
              f"{expense['category']:<{COLUMN_CATEGORY_WIDTH}} "
              f"{expense['amount']:>{COLUMN_AMOUNT_WIDTH-1},.0f}원 "
              f"{expense['description']:<{COLUMN_DESCRIPTION_WIDTH}}")

    def view_all_expenses(self) -> None:
        """모든 지출 내역을 출력합니다."""
        if not self._has_expenses():
            self._print_no_expenses_message()
            return

        self._print_expense_table_header()

        for expense in self.expenses:
            self._print_expense_row(expense)

        self._print_table_separator(TABLE_WIDTH_FULL)
        print(f"총 {len(self.expenses)}개의 지출 내역\n")

    def calculate_total(self) -> float:
        """
        총 지출액을 계산하여 반환합니다.

        Returns:
            float: 총 지출액
        """
        return sum(expense['amount'] for expense in self.expenses)

    def view_total(self) -> None:
        """총 지출액을 출력합니다."""
        total = self.calculate_total()
        print(f"\n총 지출액: {total:,.0f}원\n")

    def _calculate_category_totals(self) -> Dict[str, float]:
        """
        카테고리별 지출 합계를 계산합니다.

        Returns:
            Dict[str, float]: 카테고리명을 키로, 합계 금액을 값으로 하는 딕셔너리
        """
        category_totals = defaultdict(float)
        for expense in self.expenses:
            category_totals[expense['category']] += expense['amount']
        return dict(category_totals)

    def _print_category_table_header(self) -> None:
        """카테고리별 지출 테이블의 헤더를 출력합니다."""
        print()
        self._print_table_separator(TABLE_WIDTH_CATEGORY)
        print(f"{'카테고리':<{COLUMN_CATEGORY_NAME_WIDTH}} "
              f"{'금액':<{COLUMN_CATEGORY_AMOUNT_WIDTH}}")
        self._print_table_separator(TABLE_WIDTH_CATEGORY)

    def _print_category_row(self, category: str, total: float) -> None:
        """
        카테고리별 지출 한 행을 출력합니다.

        Args:
            category: 카테고리명
            total: 해당 카테고리의 총 지출액
        """
        print(f"{category:<{COLUMN_CATEGORY_NAME_WIDTH}} "
              f"{total:>{COLUMN_CATEGORY_AMOUNT_WIDTH-1},.0f}원")

    def view_by_category(self) -> None:
        """카테고리별 지출을 출력합니다."""
        if not self._has_expenses():
            self._print_no_expenses_message()
            return

        category_totals = self._calculate_category_totals()
        self._print_category_table_header()

        for category in sorted(category_totals.keys()):
            self._print_category_row(category, category_totals[category])

        self._print_table_separator(TABLE_WIDTH_CATEGORY)
        print(f"{'합계':<{COLUMN_CATEGORY_NAME_WIDTH}} "
              f"{self.calculate_total():>{COLUMN_CATEGORY_AMOUNT_WIDTH-1},.0f}원\n")

    def save_expenses(self) -> None:
        """지출 내역을 파일에 저장합니다."""
        try:
            with open(self.filename, 'w', encoding=ENCODING) as f:
                json.dump(self.expenses, f, ensure_ascii=False, indent=JSON_INDENT)
            print(MSG_SAVED.format(filename=self.filename))
        except Exception as e:
            print(MSG_SAVE_ERROR.format(error=e))

    def load_expenses(self) -> None:
        """파일에서 지출 내역을 불러옵니다."""
        try:
            with open(self.filename, 'r', encoding=ENCODING) as f:
                self.expenses = json.load(f)
            print(MSG_LOADED.format(filename=self.filename, count=len(self.expenses)))
        except FileNotFoundError:
            print(MSG_NEW_START)
            self.expenses = []
        except json.JSONDecodeError:
            print(MSG_INVALID_FORMAT)
            self.expenses = []
        except Exception as e:
            print(MSG_LOAD_ERROR.format(error=e))
            self.expenses = []
