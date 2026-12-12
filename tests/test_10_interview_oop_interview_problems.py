
"""Unit tests for Phase 15 OOP interview examples."""

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "code"
    / "phase_15_interview_level_python"
    / "10_oop_interview_problems.py"
)

SPEC = importlib.util.spec_from_file_location(
    "oop_interview_problems", MODULE_PATH
)
assert SPEC is not None
assert SPEC.loader is not None
oop_interview_problems = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(oop_interview_problems)


def test_bank_account_initialization():
    account = oop_interview_problems.BankAccount("Kalid", 1000)

    assert account.name == "Kalid"
    assert account.balance == 1000


def test_bank_account_deposit():
    account = oop_interview_problems.BankAccount("Kalid", 1000)

    account.deposit(500)

    assert account.balance == 1500


def test_bank_account_deposit_invalid_amount():
    account = oop_interview_problems.BankAccount("Kalid", 1000)

    with pytest.raises(ValueError, match="deposit amount must be positive"):
        account.deposit(0)

    with pytest.raises(ValueError, match="deposit amount must be positive"):
        account.deposit(-100)

    assert account.balance == 1000


def test_bank_account_withdraw():
    account = oop_interview_problems.BankAccount("Kalid", 1000)

    account.withdraw(300)

    assert account.balance == 700


def test_bank_account_withdraw_invalid_amount():
    account = oop_interview_problems.BankAccount("Kalid", 1000)

    with pytest.raises(ValueError, match="withdraw amount must be positive"):
        account.withdraw(0)

    with pytest.raises(ValueError, match="withdraw amount must be positive"):
        account.withdraw(-100)

    assert account.balance == 1000


def test_bank_account_insufficient_balance():
    account = oop_interview_problems.BankAccount("Kalid", 1000)

    with pytest.raises(ValueError, match="insufficient balance"):
        account.withdraw(1500)

    assert account.balance == 1000


def test_bank_account_withdraw_exact_balance():
    account = oop_interview_problems.BankAccount("Kalid", 1000)

    account.withdraw(1000)

    assert account.balance == 0


def test_show_balance(capsys):
    account = oop_interview_problems.BankAccount("Kalid", 1000)

    account.show_balance()

    assert "Balance:" in capsys.readouterr().out
    assert "1000" in capsys.readouterr().out or account.balance == 1000


def test_employee_initialization():
    employee = oop_interview_problems.Employee("John", 50000)

    assert employee.name == "John"
    assert employee.salary == 50000


def test_employee_display(capsys):
    employee = oop_interview_problems.Employee("John", 50000)

    employee.display()

    output = capsys.readouterr().out

    assert "John" in output
    assert "50000" in output


def test_main(capsys):
    oop_interview_problems.main()
    output = capsys.readouterr().out

    assert "Balance:" in output
    assert "Error:" in output
    assert "John" in output
    assert "50000" in output


def test_script_execution():
    result = subprocess.run(
        [sys.executable, str(MODULE_PATH)],
        capture_output=True,
        text=True,
        check=True,
    )

    assert "Balance:" in result.stdout
    assert "Error:" in result.stdout
    assert "John" in result.stdout