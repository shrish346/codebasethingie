"""Tests for the worked example, and a model of what OA hidden tests look like.

Run:  python3 -m pytest formats/progressive/crash_course/worked_example -q
"""
from bank_system import BankSystem, CASHBACK_DELAY_MS

DAY = CASHBACK_DELAY_MS


def make():
    b = BankSystem()
    b.create_account(1, "acc1")
    b.create_account(2, "acc2")
    b.create_account(3, "acc3")
    return b


# ---------- Level 1 ----------

def test_create_duplicate_fails():
    b = BankSystem()
    assert b.create_account(1, "a") is True
    assert b.create_account(2, "a") is False


def test_deposit_returns_new_balance():
    b = make()
    assert b.deposit(4, "acc1", 100) == 100
    assert b.deposit(5, "acc1", 50) == 150


def test_deposit_missing_account_is_none():
    assert make().deposit(4, "nope", 10) is None


def test_transfer_happy_path_returns_source_balance():
    b = make()
    b.deposit(4, "acc1", 100)
    assert b.transfer(5, "acc1", "acc2", 30) == 70
    assert b.deposit(6, "acc2", 0) == 30


def test_transfer_failures_do_not_mutate():
    b = make()
    b.deposit(4, "acc1", 100)
    assert b.transfer(5, "acc1", "acc1", 10) is None      # same account
    assert b.transfer(6, "acc1", "ghost", 10) is None     # missing target
    assert b.transfer(7, "acc1", "acc2", 101) is None     # insufficient
    assert b.deposit(8, "acc1", 0) == 100
    assert b.deposit(9, "acc2", 0) == 0


# ---------- Level 2 ----------

def test_top_spenders_format_and_tiebreak():
    b = make()
    b.deposit(4, "acc1", 100)
    b.deposit(5, "acc2", 100)
    b.transfer(6, "acc1", "acc3", 40)
    b.transfer(7, "acc2", "acc3", 40)
    assert b.top_spenders(8, 3) == ["acc1(40)", "acc2(40)", "acc3(0)"]


def test_top_spenders_n_larger_than_accounts():
    assert make().top_spenders(4, 10) == ["acc1(0)", "acc2(0)", "acc3(0)"]


def test_incoming_does_not_count_as_outgoing():
    b = make()
    b.deposit(4, "acc1", 100)
    b.transfer(5, "acc1", "acc2", 60)
    assert b.top_spenders(6, 2) == ["acc1(60)", "acc2(0)"]


# ---------- Level 3 ----------

def test_pay_ids_are_global_and_sequential():
    b = make()
    b.deposit(4, "acc1", 1000)
    b.deposit(5, "acc2", 1000)
    assert b.pay(6, "acc1", 100) == "payment1"
    assert b.pay(7, "acc2", 100) == "payment2"


def test_cashback_arrives_exactly_at_due_time():
    b = make()
    b.deposit(4, "acc1", 1000)
    b.pay(10, "acc1", 250)                           # cashback = 5
    assert b.get_payment_status(10 + DAY - 1, "acc1", "payment1") == "IN_PROGRESS"
    assert b.get_payment_status(10 + DAY, "acc1", "payment1") == "CASHBACK_RECEIVED"
    assert b.deposit(10 + DAY + 1, "acc1", 0) == 755


def test_payment_status_wrong_owner_is_none():
    b = make()
    b.deposit(4, "acc1", 1000)
    b.pay(5, "acc1", 100)
    assert b.get_payment_status(6, "acc2", "payment1") is None
    assert b.get_payment_status(7, "acc1", "payment99") is None


def test_payment_counts_toward_outgoing_but_cashback_does_not_reduce_it():
    b = make()
    b.deposit(4, "acc1", 1000)
    b.pay(5, "acc1", 100)
    assert b.top_spenders(5 + DAY, 1) == ["acc1(100)"]


# ---------- Level 4 ----------

def test_merge_moves_balance_outgoing_and_payments():
    b = make()
    b.deposit(4, "acc1", 100)
    b.deposit(5, "acc2", 500)
    b.pay(6, "acc2", 100)                            # cashback 2, pending
    assert b.merge_accounts(7, "acc1", "acc2") is True
    assert b.deposit(8, "acc2", 1) is None           # acc2 is gone
    assert b.get_payment_status(9, "acc1", "payment1") == "IN_PROGRESS"
    assert b.deposit(6 + DAY, "acc1", 0) == 502      # 100 + 400 + 2 cashback
    assert b.top_spenders(6 + DAY + 1, 1) == ["acc1(100)"]


def test_merge_invalid():
    b = make()
    assert b.merge_accounts(4, "acc1", "acc1") is False
    assert b.merge_accounts(5, "acc1", "ghost") is False


def test_get_balance_history():
    b = make()
    b.deposit(10, "acc1", 100)
    b.deposit(20, "acc1", 50)
    assert b.get_balance(30, "acc1", 0) is None      # before creation
    assert b.get_balance(31, "acc1", 1) == 0         # at creation
    assert b.get_balance(32, "acc1", 15) == 100
    assert b.get_balance(33, "acc1", 20) == 150      # inclusive at exact time


def test_get_balance_sees_cashback_at_due_time():
    b = make()
    b.deposit(10, "acc1", 1000)
    b.pay(20, "acc1", 100)
    b.deposit(20 + DAY + 5, "acc1", 0)               # triggers processing
    assert b.get_balance(20 + DAY + 6, "acc1", 20 + DAY - 1) == 900
    assert b.get_balance(20 + DAY + 7, "acc1", 20 + DAY) == 902
