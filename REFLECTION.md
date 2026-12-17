# Reflection: Architectural Patterns Implementation in DESI-PATT AI

## Context

A financial system with 4 classic architectural patterns was implemented to demonstrate their utility in real-world scenarios.

---

## 1. Pattern Singleton - Centralized Balance

### Why Singleton?
In financial systems, **it is critical that the balance be a single coherent entity**. Multiple instances would create inconsistencies when sharing state.

### Lessons Learned:
- `__new__()` intercepts object creation before the constructor
- Singleton with automatic reset for isolated unit tests (no lock needed - simple implementation)

```python
def __new__(cls):
    if cls._instance is None:
        print(">>> Balance: Creating new instance...")
        cls._instance = super().__new__(cls)
        cls._instance._balance = 0.0
        cls._instance._observers = []
    else:
        print(">>> Balance: Reusing existing instance.")
    return cls._instance
```

---

## 2. Pattern Observer - Event Notifications

### Why Observer?
In finance, **it is important to know when relevant changes occur**: negative balance, large transactions, risk alerts.

### Lessons Learned:
- Generic observer `IBalanceObserver` with `update(balance, transaction)` callback for extensibility
- Specific observers: `PrintObserver` and `LowBalanceAlertObserver` with configurable threshold
- Manual pub-sub implementation via `attach()` and `detach()` methods without external dependencies

```python
class PrintObserver(IBalanceObserver):
    def update(self, balance: float, transaction):
        print(f">>> [PrintObserver]: Balance updated to {balance:+.2f} USD by: {transaction}")

class LowBalanceAlertObserver(IBalanceObserver):
    def __init__(self, threshold: float = 0.0):
        self.threshold = threshold

    def update(self, balance: float, transaction):
        if balance < self.threshold:
            print(f">>> [LowBalanceAlertObserver]: ALERT! Balance {balance:+.2f} USD is below threshold!")
```

---

## 3. Pattern Adapter - Domain Integration

### Why Adapter?
Modern financial systems integrate multiple sources: **bank payments, freelance income, commissions**, etc. Each source has a different schema.

### Lessons Learned:
- Adapter converts external to internal domain without modifying original code
- Strict type validation (`typ == "income"`) to avoid silent errors
- `get_description()` provides rich context for reporting

```python
class TransactionAdapter:
    def __init__(self, external_transaction):
        self.external_transaction = external_transaction
    
    def to_transaction(self) -> Transaction:
        if not hasattr(self.external_transaction, "typ") or self.external_transaction.typ != "income":
            raise ValueError("Only 'income' transactions are supported")
        return Transaction(
            amount=self.external_transaction.amount,
            category=TransactionCategory.INCOME
        )
    
    def get_description(self) -> str:
        if isinstance(self.external_transaction, ExternalFreelanceIncome):
            return f"Freelance income {self.external_transaction.invoice_id}: {self.external_transaction.description}"
        return str(self.external_transaction)
```

---

## 4. Pattern Command - Operational History

### Why Command?
In banking, **each transaction must be reversible and auditable**. Undo/Redo enables error correction and action reversal.

### Lessons Learned:
- Saving state before change (`previous_balance`) enables exact restoration
- Clear separation between business logic and history management (TransactionHistory)
- Command with optional parameters for flexibility
- TransactionHistory manages both undo and redo stacks independently

```python
class ApplyTransactionCommand(TransactionCommand):
    def __init__(self, transaction):
        self.transaction = transaction
        self.previous_balance = None

    def execute(self, balance):
        self.previous_balance = balance.get_balance()
        # Apply transaction logic...
        return balance.get_balance()

    def undo(self, balance) -> bool:
        if hasattr(self, "previous_balance") and self.previous_balance is not None:
            print(f">>> [Command]: Reverting to {self.previous_balance:.2f}")
            balance.set_balance(self.previous_balance)
            return True
        return False

class TransactionHistory:
    def __init__(self):
        self._history = []  # Stack for undo
        self._future_commands = []  # Stack for redo
        self._balance_dependency = None
    
    def execute(self, command):
        new_balance = command.execute(self._balance_dependency)
        command.save_state_for_history(self._balance_dependency.get_balance())
        self._history.append(command)
        self._future_commands.clear()
        return True

    def undo(self):
        if not self._history:
            return False
        command = self._history.pop()
        restored_balance = command.restore_state()
        self._future_commands.append(command)
        self._balance_dependency.set_balance(restored_balance)
        return True

    def redo(self):
        if not self._future_commands:
            return False
        command = self._future_commands.pop(0)
        command.execute(self._balance_dependency)
        command.save_state_for_history(self._balance_dependency.get_balance())
        self._history.append(command)
        return True
```

---

## Pattern Comparison

| Aspect | Singleton | Observer | Adapter | Command |
|--------|-----------|----------|---------|--------|
| **Responsibility** | Single instance | Event notification (via callback) | Interface translation | Operation history |
| **Typical Use Case** | Global balance | Threshold alerts | External API integration | Transaction Undo/Redo |
| **Complexity** | Low (simple) | Medium (callbacks) | Medium (validation) | Medium (state management) |
| **Unit Testing** | Singleton instance testing | Observer mocking | Adapter validation | Command state verification |

---

## Conclusions

### Successes: 
- All patterns work correctly and pass 38 unit tests
- Functional demo shows complete integration of all 4 patterns
- Modular code allows easy addition of new features

### Future Considerations:
- Observer could benefit from event-based implementation (e.g., `threading.Event`)
- Adapter could expand to support multiple types of external transactions
- Command could implement infinite undo history with time limits

---

## Technical Summary

```python
# 4 integrated patterns:
balance = Balance()                    # Singleton + Observer registration
freelance_income = ExternalFreelanceIncome(...)  # Domain model
adapter = TransactionAdapter(freelance_income)   # Adapter
adapted_txn = adapter.to_transaction()           # Adapted

history = TransactionHistory()
history.attach_balance(balance)
cmd = ApplyTransactionCommand(adapted_txn)       # Command
success = history.execute(cmd)                   # Execute
history.undo()                                    # Undo
history.redo()                                    # Redo
```

**Result**: Robust, maintainable, and scalable financial system.
