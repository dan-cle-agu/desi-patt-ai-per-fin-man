# DESI-PATT AI

## Overview
This module implements 4 classic architectural patterns:
1. Singleton (Balance)
2. Observer (Balance + Observers)
3. Adapter (TransactionAdapter)
4. Command (ApplyTransactionCommand)
---
## Implemented Patterns

### 1. Pattern Singleton - Balance
---

## Tests and Demo

### Running Tests
```bash
python -m unittest discover -v
```

**Result**: 39 tests PASSED (0 errors, 0 failures)

### Running Demo
```bash
python main.py
```

#### Expected Output:
```
======================================================================
DEMO: Demonstration of 4 Architectural Patterns
======================================================================

>>> Balance: Creating new instance...
>>> Singleton created: Net Balance: +0.00 USD

>>> [LowBalanceAlertObserver] Initializing Observer with threshold of +100.00
>>> [Balance]: Registered PrintObserver
>>> [Balance]: Registered LowBalanceAlertObserver

>>> Balance: Reusing existing instance.
>>> Singleton verified: True

>>> Balance: Adding income of 1200.00 USD
>>> [PrintObserver]: Balance updated to +1200.00 USD by: [INCOME] 1200.00 USD
>>> Adapter: [INCOME] 1200.00 USD
>>> Balance: Subtracting expense of 1300.00 USD
>>> [PrintObserver]: Balance updated to -100.00 USD by: [EXPENSE] 1300.00 USD
>>> [LowBalanceAlertObserver]: ALERT! Balance -100.00 USD is below threshold 100.00 USD by [EXPENSE] 1300.00 USD!

>>> Balance: Resetting balance to 0.0
>>> Balance: Adding income of 100.00 USD
>>> TransactionHistory: Command executed. Balance: +100.00 USD
>>> Command execute: +100.000000
>>> Balance: Setting balance to 0.00 USD
>>> TransactionHistory: Undo successful. Balance restored to +0.00 USD
>>> Balance after undo: +0.000000
>>> Undo successful: balance restored correctly to 0.00 USD
>>> Balance: Adding income of 50.00 USD
>>> TransactionHistory: Command executed. Balance: +50.00 USD
>>> Command execute 2nd time: +50.000000
>>> Balance: Setting balance to 0.00 USD
>>> TransactionHistory: Undo successful. Balance restored to +0.00 USD
>>> Balance after 2nd undo: +0.000000
>>> Balance: Adding income of 50.00 USD
>>> TransactionHistory: Redo successful. Balance restored to +0.00 USD
>>> Command redo: +50.000000
>>> Redo successful!

Demonstration of Command Pattern with Undo/Redo completed.
```

---

## Project Structure

```
desi-patt-ai-per-fin-man/
├── balance/                           # Pattern Singleton + Observer
│   ├── __init__.py                    # Exports: Balance, IBalanceObserver, PrintObserver, LowBalanceAlertObserver
│   ├── balance.py                     # Balance (Singleton) + attach/detach/notify methods
│   └── balance_observer.py            # IBalanceObserver + Observer implementations
├── command/                           # Pattern Command
│   ├── __init__.py                    # Exports: ApplyTransactionCommand, ExternalFreelanceIncome, TransactionHistory
│   └── transaction_command.py         # TransactionCommand abstract + concrete commands
├── transaction/                       # Domain Models + Adapter
│   ├── __init__.py                    # Exports: TransactionCategory, Transaction, ExternalFreelanceIncome, TransactionAdapter
│   ├── transaction_category.py        # Category enum (INCOME, EXPENSE)
│   ├── transaction.py                 # Transaction with amount and category
│   ├── external_income_transaction.py # ExternalFreelanceIncome model
│   └── transaction_adapter.py         # Adapter implementation + Transaction class defined here
├── main.py                            # Functional demo
├── README.md
└── docs/
    └── REFLECTION.md                   # Reflection on patterns
```

---

## Summary

| Pattern | Module | Key Element |
|---------|--------|------------|
| **Singleton** | `balance/balance.py` | `_instance`, `__new__()` |
| **Observer** | `balance/balance_observer.py` | `update(balance, transaction)` |
| **Adapter** | `transaction/transaction_adapter.py` | `to_transaction()` + ExternalFreelanceIncome |
| **Command** | `command/transaction_command.py` | `execute()`, `undo()`, `redo()` with TransactionHistory |

---

#### Purpose
Guarantees a single instance of the  object throughout the system.

#### Implementation: 


#### Features
- Singleton via  method (thread-safe)
- Methods: apply_transaction(), reset(), summary(), get_balance(), attach_balance(), detach()
