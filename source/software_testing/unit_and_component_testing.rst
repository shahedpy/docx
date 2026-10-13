.. _unit-and-component-testing:

Unit and Component Testing
===========================

Unit testing and component testing check small parts of the software in
controlled isolation before they are combined with other parts. This page
covers unit isolation, test doubles, the Arrange–Act–Assert pattern,
test-driven development, component interfaces and interface testing.

Unit Testing
------------

Unit testing checks an individual function, method, class or module in
controlled isolation.

- The developer usually knows the internal structure and selects focused
  cases.
- Isolation reduces uncertainty about the source of a failure.

Isolation in Unit Testing
~~~~~~~~~~~~~~~~~~~~~~~~~~

Isolation means testing a single unit independently from its external
dependencies so that any detected problem can be attributed to that unit
only.

- A **test driver** is a piece of test code that calls and executes the unit
  under test.
- **Stubs** replace dependencies and provide controlled responses.
- **Mocks** record interactions and verify that the unit calls its
  dependencies correctly.

Automated Unit Testing
~~~~~~~~~~~~~~~~~~~~~~~

An automated unit test prepares the state, invokes the unit and checks
assertions without manual judgement.

- Tests must be repeatable, independent and fast enough for frequent
  execution.
- A failing assertion identifies the expected and observed difference.

.. _arrange-act-assert:

The Arrange–Act–Assert Pattern
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

This is the standard structure for writing clear, maintainable unit tests:

1. **Arrange** — create inputs and substitutes (mocks, stubs).
2. **Act** — call the unit under test.
3. **Assert** — check outputs and effects.
4. **Clean up** — restore shared state if necessary.

Unit Test Case Categories
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 25 50

   * - Case category
     - Purpose
   * - Normal case
     - Confirm expected use
   * - Boundary case
     - Target limits and off-by-one faults
   * - Invalid or exceptional case
     - Check rejection, exception and recovery behavior

.. _fee-payment-unit-tests:

.. admonition:: Practical example — university fee-payment system

   The function ``payable(fee, paid)`` calculates the remaining amount a
   student must pay. It rejects negative inputs and overpayments.

   .. code-block:: python

      def payable(fee: float, paid: float) -> float:
          """Return the remaining payable amount.

          Raises ValueError for negative inputs or overpayment.
          """
          if fee < 0:
              raise ValueError("Fee must not be negative")
          if paid < 0:
              raise ValueError("Paid amount must not be negative")
          if paid > fee:
              raise ValueError("Paid amount exceeds fee")
          return fee - paid

   **Normal, boundary and invalid test cases:**

   .. code-block:: python

      import pytest

      # --- Normal cases ---

      def test_partial_payment():
          assert payable(5000, 2000) == 3000

      def test_full_payment():
          assert payable(5000, 5000) == 0

      # --- Boundary cases ---

      def test_zero_paid():
          assert payable(5000, 0) == 5000

      def test_paid_equals_fee():
          assert payable(1000, 1000) == 0

      def test_one_taka_remaining():
          assert payable(1000, 999) == 1

      # --- Invalid cases ---

      def test_negative_fee():
          with pytest.raises(ValueError, match="Fee must not be negative"):
              payable(-100, 50)

      def test_negative_paid():
          with pytest.raises(ValueError, match="Paid amount must not be negative"):
              payable(5000, -1)

      def test_overpayment():
          with pytest.raises(ValueError, match="Paid amount exceeds fee"):
              payable(5000, 5001)

   **Expected results:**

   =========  ====================  ===============  =================
   Test       Input (fee, paid)     Expected         Category
   =========  ====================  ===============  =================
   TC-01      (5000, 2000)          3000             Normal
   TC-02      (5000, 5000)          0                Normal
   TC-03      (5000, 0)             5000             Boundary
   TC-04      (1000, 1000)          0                Boundary
   TC-05      (1000, 999)           1                Boundary
   TC-06      (-100, 50)            ValueError       Invalid
   TC-07      (5000, -1)            ValueError       Invalid
   TC-08      (5000, 5001)          ValueError       Invalid
   =========  ====================  ===============  =================

.. admonition:: Worked example — withdraw function

   Function ``withdraw(balance, amount)`` rejects non-positive amounts and
   amounts above the balance. Otherwise it returns the new balance.

   ======================  ============================================
   Case                    Analysis
   ======================  ============================================
   Normal                  ``withdraw(1000, 300)`` returns 700.
   Boundaries              Amount 1000 returns 0; amount 1001 is
                           rejected.
   Invalid and dependency  Amounts 0 and −1 are rejected; notification
                           or database service may be mocked.
   ======================  ============================================

Static and Dynamic Unit Evaluation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 35 35

   * - Static unit evaluation
     - Dynamic unit testing
   * - Review algorithms and contracts
     - Execute cases and assertions
   * - Run static analysis
     - Measure branch behavior
   * - Check complexity and data flow
     - Check exceptions and state changes

Unit Testing in Extreme Programming
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Extreme Programming treats automated unit tests as a continuous development
asset rather than a final verification step.

- Developers write tests before or with production code.
- The complete unit suite runs after every small change.
- Refactoring remains safer because tests detect behavioral regression.

For XP as a development methodology, see :doc:`SDLC Models
<../software_engineering/sdlc_models>`.

.. _test-driven-development:

Test-Driven Development
~~~~~~~~~~~~~~~~~~~~~~~~

TDD follows a short **red–green–refactor** cycle for each small behavior:

1. **Write a failing test** — define the expected behavior first.
2. **Write minimal code** — make the test pass with the simplest solution.
3. **Run all tests** — confirm nothing else broke.
4. **Refactor** — improve structure while tests keep passing.

Mocks, Stubs and Test Drivers
-------------------------------

Test doubles replace real dependencies during testing. The three most common
types serve different purposes:

.. list-table::
   :header-rows: 1
   :widths: 15 45 25

   * - Type
     - Purpose
     - Example
   * - Stub
     - Returns predetermined data to the caller
     - A stub database that always returns a fixed student record
   * - Mock
     - Records calls and verifies interaction patterns
     - Verify that a payment gateway was called exactly once
   * - Test driver
     - Calls the unit under test with controlled inputs
     - A test function that invokes ``payable()`` with specific arguments

.. _fee-payment-mock-example:

.. admonition:: Practical example — mocking in the fee-payment system

   The payment system calls a student database to look up fee amounts. During
   unit testing, the database is replaced with a mock.

   .. code-block:: python

      from unittest.mock import Mock, patch

      class PaymentService:
          def __init__(self, student_db):
              self.student_db = student_db

          def calculate_due(self, student_id: str) -> float:
              """Look up the student's fee and payments, return the balance."""
              record = self.student_db.get_student(student_id)
              if record is None:
                  raise ValueError(f"Student {student_id} not found")
              return payable(record["fee"], record["paid"])

      # --- Test with a mock ---

      def test_calculate_due_normal():
          mock_db = Mock()
          mock_db.get_student.return_value = {"fee": 5000, "paid": 2000}

          service = PaymentService(mock_db)
          result = service.calculate_due("STU-001")

          assert result == 3000
          mock_db.get_student.assert_called_once_with("STU-001")

      def test_calculate_due_student_not_found():
          mock_db = Mock()
          mock_db.get_student.return_value = None

          service = PaymentService(mock_db)
          with pytest.raises(ValueError, match="not found"):
              service.calculate_due("INVALID")

   The mock isolates the unit test from the real database. It also verifies
   that the service calls ``get_student`` exactly once with the correct
   student ID.

Component Testing
------------------

Component testing checks a group of integrated units through the component's
public interfaces. Internal units may already pass while their interaction
still fails. Focus moves toward contracts, data exchange, state and error
propagation.

Common Interface Types
~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 25 50

   * - Interface type
     - Example risk
   * - Parameter interface
     - Wrong order, type, unit or valid range
   * - Shared-memory or data interface
     - Stale data, race or inconsistent structure
   * - Message or service interface
     - Wrong format, sequence, timeout or response code

Interface Error Categories
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 25 50

   * - Error type
     - Description
   * - Interface misuse
     - Caller supplies incorrect data or sequence
   * - Interface misunderstanding
     - Caller assumes behavior the provider does not guarantee
   * - Timing error
     - Components interact at the wrong time or fail under delay

Interface Testing Guidelines
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Interface tests should target assumptions that individual unit tests cannot
reveal:

- Exercise extreme and invalid parameter values.
- Force timeouts, unavailable services and partial responses.
- Vary call order, repetition and concurrency where state matters.

.. _fee-payment-interface-example:

.. admonition:: Practical example — payment service interface testing

   A payment component calls a bank service. Unit tests pass, but production
   sometimes receives a delayed response after the local timeout and creates
   a duplicate retry.

   ==================  =============================================
   Aspect              Analysis
   ==================  =============================================
   Problem             Timing and protocol-state error across the
                       service interface.
   Test 1              Delayed success after timeout — the bank
                       responds after the payment service has already
                       timed out.
   Test 2              Repeated response with the same transaction
                       ID — the service must remain idempotent.
   Oracle              At most one payment is recorded and retries
                       remain idempotent.
   ==================  =============================================

   .. code-block:: python

      from unittest.mock import Mock, patch
      import pytest

      class BankService:
          """Simulates the bank API."""
          def process_payment(self, transaction_id: str, amount: float) -> dict:
              raise NotImplementedError

      class PaymentProcessor:
          def __init__(self, bank: BankService):
              self.bank = bank
              self.processed_transactions = set()

          def pay(self, transaction_id: str, amount: float) -> str:
              """Process payment idempotently."""
              if transaction_id in self.processed_transactions:
                  return "already_processed"
              try:
                  result = self.bank.process_payment(transaction_id, amount)
                  self.processed_transactions.add(transaction_id)
                  return result["status"]
              except TimeoutError:
                  return "timeout"

      # --- Interface tests ---

      def test_idempotent_duplicate_payment():
          """The same transaction ID must not be processed twice."""
          mock_bank = Mock()
          mock_bank.process_payment.return_value = {"status": "success"}

          processor = PaymentProcessor(mock_bank)
          first = processor.pay("TXN-001", 5000)
          second = processor.pay("TXN-001", 5000)

          assert first == "success"
          assert second == "already_processed"
          mock_bank.process_payment.assert_called_once()

      def test_timeout_handling():
          """A timeout must not leave the transaction in an inconsistent state."""
          mock_bank = Mock()
          mock_bank.process_payment.side_effect = TimeoutError()

          processor = PaymentProcessor(mock_bank)
          result = processor.pay("TXN-002", 3000)

          assert result == "timeout"
          assert "TXN-002" not in processor.processed_transactions

Related Topics
--------------

- :doc:`testing_fundamentals` — test case design and selection approaches.
- :doc:`integration_testing` — combining components and testing their
  interactions.
- :doc:`test_automation` — Python and pytest automation patterns.
