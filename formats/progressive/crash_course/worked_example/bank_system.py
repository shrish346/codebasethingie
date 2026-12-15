"""
Worked example: a 4-level progressive OA ("Bank System"), fully solved.

Read this alongside GUIDE.md section 5. Comments marked [L1]..[L4] show which
level introduced each piece, so you can see how the design grows.

Conventions used by this problem (typical of CodeSignal progressive OAs):
  - Every public method takes `timestamp` (int, milliseconds) as its first arg.
  - Timestamps across calls are strictly increasing.
  - Failure is signalled by returning None / False, never by raising.
"""

from bisect import bisect_right
from collections import deque

CASHBACK_DELAY_MS = 24 * 60 * 60 * 1000  # [L3] 24 hours
CASHBACK_PERCENT = 2                     # [L3]


class Account:
    """All per-account state lives here, so every level just adds fields."""

    def __init__(self, account_id: str, created_at: int):
        self.id = account_id
        self.balance = 0            # [L1] source of truth for money
        self.outgoing = 0           # [L2] total transferred out + paid
        # [L4] balance history as two parallel sorted lists, for bisect.
        self.history_times = [created_at]
        self.history_balances = [0]

    def record(self, timestamp: int) -> None:
        """[L4] Append the current balance to history. Call after EVERY change."""
        if self.history_times[-1] == timestamp:
            # Two changes at the same timestamp: keep only the final balance.
            self.history_balances[-1] = self.balance
        else:
            self.history_times.append(timestamp)
            self.history_balances.append(self.balance)


class BankSystem:
    def __init__(self):
        self.accounts: dict[str, Account] = {}      # [L1]
        # [L3] payment_id -> {"account_id", "cashback", "status"}
        self.payments: dict[str, dict] = {}
        # [L3] (due_timestamp, payment_id), always sorted because timestamps
        # only increase, so a deque (pop from the left) is enough; no heap needed.
        self.pending_cashbacks: deque = deque()
        self.payment_counter = 0                    # [L3]

    # ---------- internal helpers ----------

    def _process_due(self, timestamp: int) -> None:
        """[L3] Apply every scheduled cashback due at or before `timestamp`.

        Called as the FIRST line of every public method. Scheduled events
        must fire before the operation that happens at the same time.
        """
        while self.pending_cashbacks and self.pending_cashbacks[0][0] <= timestamp:
            due, payment_id = self.pending_cashbacks.popleft()
            payment = self.payments[payment_id]
            account = self.accounts[payment["account_id"]]
            account.balance += payment["cashback"]
            account.record(due)  # [L4] history uses the DUE time, not "now"
            payment["status"] = "CASHBACK_RECEIVED"

    # ---------- Level 1 ----------

    def create_account(self, timestamp: int, account_id: str) -> bool:
        self._process_due(timestamp)
        if account_id in self.accounts:
            return False
        self.accounts[account_id] = Account(account_id, timestamp)
        return True

    def deposit(self, timestamp: int, account_id: str, amount: int) -> int | None:
        self._process_due(timestamp)
        account = self.accounts.get(account_id)
        if account is None:
            return None
        account.balance += amount
        account.record(timestamp)
        return account.balance

    def transfer(self, timestamp: int, source_id: str, target_id: str,
                 amount: int) -> int | None:
        self._process_due(timestamp)
        # Validate everything before changing anything.
        if source_id == target_id:
            return None
        source = self.accounts.get(source_id)
        target = self.accounts.get(target_id)
        if source is None or target is None or source.balance < amount:
            return None
        source.balance -= amount
        target.balance += amount
        source.outgoing += amount  # [L2]
        source.record(timestamp)   # [L4]
        target.record(timestamp)   # [L4]
        return source.balance

    # ---------- Level 2 ----------

    def top_spenders(self, timestamp: int, n: int) -> list[str]:
        self._process_due(timestamp)
        ranked = sorted(self.accounts.values(), key=lambda a: (-a.outgoing, a.id))
        return [f"{a.id}({a.outgoing})" for a in ranked[:n]]

    # ---------- Level 3 ----------

    def pay(self, timestamp: int, account_id: str, amount: int) -> str | None:
        self._process_due(timestamp)
        account = self.accounts.get(account_id)
        if account is None or account.balance < amount:
            return None
        account.balance -= amount
        account.outgoing += amount
        account.record(timestamp)

        self.payment_counter += 1
        payment_id = f"payment{self.payment_counter}"
        self.payments[payment_id] = {
            "account_id": account_id,
            "cashback": amount * CASHBACK_PERCENT // 100,  # floor, integer math
            "status": "IN_PROGRESS",
        }
        self.pending_cashbacks.append((timestamp + CASHBACK_DELAY_MS, payment_id))
        return payment_id

    def get_payment_status(self, timestamp: int, account_id: str,
                           payment_id: str) -> str | None:
        self._process_due(timestamp)
        if account_id not in self.accounts:
            return None
        payment = self.payments.get(payment_id)
        if payment is None or payment["account_id"] != account_id:
            return None
        return payment["status"]

    # ---------- Level 4 ----------

    def merge_accounts(self, timestamp: int, account_id_1: str,
                       account_id_2: str) -> bool:
        self._process_due(timestamp)
        if account_id_1 == account_id_2:
            return False
        a1 = self.accounts.get(account_id_1)
        a2 = self.accounts.get(account_id_2)
        if a1 is None or a2 is None:
            return False

        # Merge checklist: move EVERY piece of state that references account 2.
        a1.balance += a2.balance                 # money
        a1.outgoing += a2.outgoing               # L2 ranking stat
        for payment in self.payments.values():   # L3 ownership + future cashbacks
            if payment["account_id"] == account_id_2:
                payment["account_id"] = account_id_1
        a1.record(timestamp)                     # L4 history
        del self.accounts[account_id_2]          # finally, remove account 2
        return True

    def get_balance(self, timestamp: int, account_id: str,
                    time_at: int) -> int | None:
        self._process_due(timestamp)
        account = self.accounts.get(account_id)
        if account is None:
            return None
        # Find the last history entry with time <= time_at.
        i = bisect_right(account.history_times, time_at) - 1
        if i < 0:
            return None  # account didn't exist yet at time_at
        return account.history_balances[i]
