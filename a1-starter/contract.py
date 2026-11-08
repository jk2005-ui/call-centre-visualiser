"""
CSC148, Winter 2024
Assignment 1

This code is provided solely for the personal and private use of
students taking the CSC148 course at the University of Toronto.
Copying for purposes other than this use is expressly prohibited.
All forms of distribution of this code, whether as given or with
any changes, are expressly prohibited.

All of the files in this directory and all subdirectories are:
Copyright (c) 2022 Bogdan Simion, Diane Horton, Jacqueline Smith
"""
import datetime
from math import ceil
from typing import Optional
from bill import Bill
from call import Call


# Constants for the month-to-month contract monthly fee and term deposit
MTM_MONTHLY_FEE = 50.00
TERM_MONTHLY_FEE = 20.00
TERM_DEPOSIT = 300.00

# Constants for the included minutes and SMSs in the term contracts (per month)
TERM_MINS = 100

# Cost per minute and per SMS in the month-to-month contract
MTM_MINS_COST = 0.05

# Cost per minute and per SMS in the term contract
TERM_MINS_COST = 0.1

# Cost per minute and per SMS in the prepaid contract
PREPAID_MINS_COST = 0.025


class Contract:
    """ A contract for a phone line

    This class is not to be changed or instantiated. It is an Abstract Class.

    === Public Attributes ===
    start:
         starting date for the contract
    bill:
         bill for this contract for the last month of call records loaded from
         the input dataset
    """
    start: datetime.date
    bill: Optional[Bill]

    def __init__(self, start: datetime.date) -> None:
        """ Create a new Contract with the <start> date, starts as inactive
        """
        self.start = start
        self.bill = None

    def new_month(self, month: int, year: int, bill: Bill) -> None:
        """ A new month has begun corresponding to <month> and <year>.
        This may be the first month of the contract.
        Store the <bill> argument in this contract and set the appropriate rate
        per minute and fixed cost.

        DO NOT CHANGE THIS METHOD
        """
        raise NotImplementedError

    def bill_call(self, call: Call) -> None:
        """ Add the <call> to the bill.

        Precondition:
        - a bill has already been created for the month+year when the <call>
        was made. In other words, you can safely assume that self.bill has been
        already advanced to the right month+year.
        """
        self.bill.add_billed_minutes(ceil(call.duration / 60.0))

    def cancel_contract(self) -> float:
        """ Return the amount owed in order to close the phone line associated
        with this contract.

        Precondition:
        - a bill has already been created for the month+year when this contract
        is being cancelled. In other words, you can safely assume that self.bill
        exists for the right month+year when the cancelation is requested.
        """
        self.start = None
        return self.bill.get_cost()


class TermContract(Contract):
    """A term contract for a phone line"""
    start: datetime.date
    end: datetime.date
    bill: Optional[Bill]
    current_month: datetime.date.year
    current_year: datetime.date.year

    def __init__(self, start: datetime, end: datetime) -> None:
        super().__init__(start)
        self.end = end
        self.deposit_refunded = False
        self.current_month = 0
        self.current_year = 0

    def new_month(self, month: int, year: int, bill: Bill) -> None:
        """Advance to new months, handle rates, and deposit"""
        # Deposit for first month as follows
        self.bill = bill
        if self.start and self.start.month == month and self.start.year == year:
            self.bill.add_fixed_cost(TERM_DEPOSIT)
        self.bill.set_rates('TERM', TERM_MINS_COST)
        self.bill.add_fixed_cost(TERM_MONTHLY_FEE)
        self.current_month = month
        self.current_year = year
        self.bill.free_min = 0

    def bill_call(self, call: Call) -> None:
        """Bill people in Term Class"""
        minutes_remaining = TERM_MINS - self.bill.free_min
        call_duration = ceil(call.duration / 60)
        if call_duration > minutes_remaining:
            self.bill.free_min, call_duration = (TERM_MINS, call_duration -
                                                 minutes_remaining)
            self.bill.add_billed_minutes(call_duration)
        else:
            self.bill.add_free_minutes(call_duration)

    def cancel_contract(self) -> float:
        """Cancel contract and return amount owed"""
        # refund deposit if contract carried to term end
        if self.current_month >= self.end.month and \
                self.current_year >= self.end.year:
            self.deposit_refunded = True
        if self.deposit_refunded:
            self.bill.add_fixed_cost(-TERM_DEPOSIT)
            return self.bill.get_cost()
        self.start = None
        return self.bill.get_cost()


class MTMContract(Contract):
    """A MTM contract for the phone line"""
    start: datetime.date

    def __init__(self, start: datetime) -> None:
        super().__init__(start)

    def new_month(self, month: int, year: int, bill: Bill) -> None:
        """Advance to a new month and update contract"""
        self.bill = bill
        self.bill.set_rates('MTM', MTM_MINS_COST)
        self.bill.add_fixed_cost(MTM_MONTHLY_FEE)


class PrepaidContract(Contract):
    """A Prepaid Contract for a phone line"""
    start: datetime.date
    balance: float

    def __init__(self, start: datetime, balance: float) -> None:
        super().__init__(start)
        self.balance = -balance

    def new_month(self, month: int, year: int, bill: Bill) -> None:
        # super().new_month(month, year, bill)
        # carry over balance from prev months, and apply top up
        self.bill = bill
        self.bill.set_rates('PREPAID', PREPAID_MINS_COST)
        self.bill.add_fixed_cost(self.balance)
        self.balance = self.bill.get_cost()
        if self.balance > -10:
            self.balance -= 25

    def cancel_contract(self) -> float:
        """Return remaining balance when cancelling contract"""
        remaining_balance = 0
        if self.balance > 0:
            remaining_balance = self.balance
        self.bill.add_fixed_cost(remaining_balance)
        return self.bill.get_cost()


# TODO: Implement the MTMContract, TermContract, and PrepaidContract


if __name__ == '__main__':
    import python_ta
    python_ta.check_all(config={
        'allowed-import-modules': [
            'python_ta', 'typing', 'datetime', 'bill', 'call', 'math'
        ],
        'disable': ['R0902', 'R0913'],
        'generated-members': 'pygame.*'
    })
