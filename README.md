PYTHON MART README AND COMPLETE PROGRAM FLOWCHART
======================================

DOCUMENT PURPOSE

This document explains the flow of the supplied Python Mart.py program,
including its main menu, banking operations, shopping categories, cart
handling, payment branches, wallet operations, bills and exit paths.

This documentation is based on the supplied 1,507-line Python Mart.py
file. It describes the program as written. It does not assume a
graphical interface, JSON database, customer-management module or other
features that are not present in that source.

1. PROJECT OVERVIEW

Python Mart is a terminal-based shopping application with an integrated
banking and wallet system.

The program combines two major subsystems:

A. SHOPPING - Browse five product categories. - Add products to a cart
using product IDs. - Add multiple quantities. - Check the cart and
calculate the total. - Proceed to payment or cancel shopping. - Pay
using an account transfer or wallet. - Generate and display a bill. -
Restore reserved stock when a cart is cancelled.

B. BANKING AND WALLET - Create a bank account. - Withdraw money. -
Transfer money between accounts. - Check account balance. - View
transaction history. - Change MPIN. - Deposit money. - Add money from a
bank account to a wallet. - Check wallet balance.

The program uses terminal input/output. Its data is held in Python
variables and dictionaries while the program is running.

2. LIBRARIES AND DATA STRUCTURES

Imported libraries: random Used to generate account numbers.

copy Used with copy.deepcopy() when storing a copy of the cart in a
bill.

Main account and financial data: accounts Maps a (name, date of birth)
tuple to an account number.

MPINS Maps account numbers to MPIN strings.

balance Maps account numbers to bank balances.

accnums List of registered account numbers.

transhistry Maps account numbers to their transaction records.

wallets Maps account numbers to wallet balances.

bills Maps account numbers to their stored bills.

Shopping data: groceries devices sports toys accessories Each category
maps product IDs to product name, price and stock.

cart2 Stores the products currently in the shopping cart, including
name, price and quantity.

cartov Stores the original stock quantity recorded for a product when it
is first added to the cart.

cart An additional dictionary declared in the source. The main shopping
flow uses cart2.

Other global values: taccnum The Python Mart merchant account number.
Payments are credited to this account in the payment logic.

ch Contains the allowed banking menu choice digits.

3. SUGGESTED HIGH-LEVEL FLOWCHART

                         [PROGRAM START]
                                |
                                v
                    [Import random and copy]
                                |
                                v
                    [Define all functions]
                                |
                                v
                [Create product/account dictionaries]
                                |
                                v
                 [Enter main while-True menu loop]
                                |
                                v
                  [Display PYTHON MART main menu]
                                |
                                v
                       [Read user choice]
                                |
          +---------------------+----------------------+
          |                     |                      |
          v                     v                      v
       Choice 1              Choice 2               Choice 3
         BUY                  BANK                  WALLET
          |                     |                      |
          v                     v                      v
      buy()                 Banking menu           Wallet menu
          |                     |                      |
          +---------------------+----------------------+
                                |
                  +-------------+-------------+
                  |                           |
                  v                           v
              Choice 4                    Choice 5
               BILLS                        EXIT
                  |                           |
                  v                           v
               Bills()                Print exit message
                  |                           |
                  +-------------+-------------+
                                |
                                v
                       Return to main loop
                     (except when program exits)

Main-menu invalid choice: - Print “Invalid input”. - Ask choise()
whether to continue. - If yes, return to the main menu. - If no, restore
cart stock, clear cart2 and break the main loop.

4. MAIN MENU — COMPLETE BRANCHES

The main menu displays:

1.  BUY
2.  BANK
3.  WALLET
4.  BILLS
5.  EXIT

Flow:

[Display main menu] | v [Read choice] | v [Is choice one of 1, 2, 3, 4,
5?] | +—+—+ | | NO YES | | v v [Print [Which choice?] invalid] | |
+——+——+——+——+——+ v | | | | | [Call 1 2 3 4 5 choise()] | | | | | | v v v
v v | buy() Banking Wallet Bills() Print | menu menu goodbye | | | | | |
| v | | | [BREAK] | | | | | +—-> Return to main menu | | | +———–> Return
to main menu | +—- “y” —-> Continue main loop | +—- “n” —-> Restore
every cart item’s stock Clear cart2 Break main loop

Choice 4 calls Bills(). Choice 5 prints “Come back again!!!!” and breaks
the main loop.

5. SHOPPING FLOW — buy()

The buy() function displays the category menu:

1.  Groceries
2.  Devices
3.  Sports
4.  Toys
5.  Accessories
6.  Check Cart
7.  Finish shopping

Flow:

[Enter buy()] | v [Display category menu] | v [Read choice] | v [Is
choice numeric?] | +—+—+ | | NO YES | | v v [Invalid [Compare choice]
input] | | +—-+—-+—-+—-+—-+—-+—-+ | | | | | | | | | 1 2 3 4 5 6 7 | | |
| | | | | | v v v v v v v | Grocery Devices Sports Toys Accessories |
s() () () () () | | | | [Display cart and total] | | | [Continue loop] |
| | v | [Finish shopping] | | | v | [Display cart/total] | | | v |
[Proceed? y or n] | /
| y n | | | | v v | pay() cartback(cart2) | | | v | Return from buy() |
+—- Call choise() | +—+—+ | | y n | | v v Continue Break buy() loop

The category functions return to buy() after the category selection
process. The cart is shared through the global cart2 dictionary.

6. PRODUCT CATEGORY FLOW

The following functions use substantially the same selection pattern:

Groceries() Devices() Sports() Toys() Accessories()

Each function uses its corresponding category dictionary.

Category dictionary: Groceries() -> groceries Devices() -> devices
Sports() -> sports Toys() -> toys Accessories()-> accessories

Common category flow:

[Enter category function] | v [Print product ID, name, price and stock]
| v [Ask for product ID(s), separated by commas] | v [Split input using
comma] | v [Process each entered product ID] | v [Does product ID exist
in this category?] | +—+—+ | | NO YES | | v v [Print [Is product already
in cart2?] not found] | +——+——+ | | NO YES | | v v [Create cart2 [Is
available stock > 0?] entry with | quantity 1] +—-+—-+ | | | | YES NO |
| | | v v | [Increase [Print out-of-stock | cart qty] message once for |
| this selection loop] | v | [Decrease stock] | | +————+ | v [Process
next entered ID] | v [Ask “Do you want to add more?”] | +——–+——–+ | | |
y n Other | | | v v v [Reset done [Display [Ask again flags and cart and
until y or n] repeat] total] | | +—+—+ | | | | y n | | | | v v | Repeat
Display cart | product and total | entry then return v [Return to buy()]

Product selection details: - Product IDs are stripped of surrounding
whitespace. - A valid product ID is added to cart2. - If the product is
already in cart2, its quantity is incremented. - Stock is decremented as
each unit is added. - cartov records the product’s stock value when it
is first added. - The local done dictionary prevents the same
out-of-stock warning from being repeatedly printed during that selection
cycle. - An unknown product ID prints a “Could not find” message.

Important source behaviour: The category functions accept
comma-separated IDs. Each occurrence of an ID represents one unit being
added. The user can enter the same ID more than once to increase its
quantity, subject to available stock.

7. CHECK CART AND FINISH SHOPPING

In buy(), choice 6 performs the following:

[Choice 6] | v [Set total = 0] | v [Print cart heading] | v [Loop
through cart2] | v [Print product, price and quantity] | v [Add price *
quantity to total] | v [Print total] | v [Return to category menu loop]

Choice 7 performs:

[Choice 7] | v [Calculate and display cart total] | v [Ask whether to
proceed with transaction] | +—- y —-> Break confirmation loop | | | v |
pay(total, cart2) | | | v | Return from buy() | +—- n —->
cartback(cart2) | | | v | Return from buy() | +—- invalid -> Print
invalid input | v Call choise() | +—–+—–+ | | y n | | v v Repeat prompt
cartback(cart2)

8. CART RESTORATION — cartback()

cartback(cart2) restores the stock reserved by the cart.

[Enter cartback(cart2)] | v [Loop through every product in cart2] | v
[Read first character of product ID] | +—–+—–+—–+—–+—–+ | | | | | G D S
T A | | | | | v v v v v Restore stock in the matching category
dictionary | | | | | +—–+—–+—–+—–+ | v [Clear cart2] | v [Return False,
cart2]

Product prefix mapping: G -> groceries D -> devices S -> sports T ->
toys A -> accessories

The function is used when the user abandons the cart or when payment
cannot be completed and the payment path returns the cart.

9. PAYMENT FLOW — pay(total, cart2)

The payment function presents three choices:

1.  Account Transfer
2.  Wallet Payment
3.  Quit

[Enter pay(total, cart2)] | v [Display payment menu] | v [Read payment
choice] | v [Is choice valid: 1, 2 or 3?] | +—+—+ | | NO YES | | v v
[Print invalid] [Which payment method?] | | v +—-+—-+ [Call choise()] |
| | 1 2 +—+—+ | | | | v v y n Account Wallet | | payment payment v v
Repeat cartback(cart2) payment menu

Choice 3 is displayed as Quit. In the supplied function, there is no
explicit choice == “3” branch. Therefore, selecting 3 does not have a
dedicated quit action in the current implementation.

10. ACCOUNT TRANSFER PAYMENT BRANCH

When payment choice is 1:

[Ask buyer account number] | v [Is account number numeric?] | +—+—+ | |
NO YES | | v v [Invalid] [Convert to integer] | | v v Call [Account
exists in accnums?] choise() | +—+—+ | | NO YES | | v v [Account [Ask
MPIN] not found] | | v | [MPIN numeric?] | | | +—+—+ | | | | NO YES | |
| | v v | [Invalid] [MPIN matches?] | | | +—+—+ | | | | NO YES | | | | v
v | [Incorrect] [Compare total with | MPIN] bank balance] | | | +—-+—-+
| | | | Sufficient Insufficient | | | | v v | [Credit [Ask whether |
merchant to check wallet] | account] | | | +—-+—-+ | | | | | | y n | | |
| | | v v | | [Compare Call choise() | | wallet / return | | funds] | |
| | | +—+—+ | | | | | | Enough Not enough | | | | | | v v | | Ask
whether Return cart | | to deduct with cartback() | | from wallet | | |
| | +–+–+ | | | | | | y n | | | | | | v v | | Deduct Return/ | | wallet
cartback() | | +——————-+ | v [Create bill ID] | v [Copy cart into bills]
| v [Display bill using pbill()] | v [Clear cart2] | v [Print thank-you
message] | v [Return from payment]

Account payment operations in the source: - The buyer account balance is
reduced by the cart total. - The merchant account balance is credited in
the regular sufficient-bank- balance path. - Transaction history is
recorded using transhistory(). - The cart is deep-copied into the
buyer’s bills dictionary. - The bill is printed and the cart is cleared.

Wallet fallback from account payment: - If bank balance is insufficient,
the program asks whether to check the wallet. - If wallet funds are
insufficient, cartback() is called. - If wallet funds are sufficient,
the program asks whether to deduct from the wallet. - If the user
confirms, wallet balance is reduced and a bill is created. - The
supplied fallback code has different balance/history operations from the
regular account-transfer path; see the implementation notes below.

11. WALLET PAYMENT BRANCH

When payment choice is 2:

[Ask for wallet account number] | v [Is account number numeric?] | +—+—+
| | NO YES | | v v [Invalid] [Convert to integer] | | v v Call [Account
exists in wallets?] choise() | +–+–+ | | NO YES | | v v [Wallet [Is
wallet balance >= total?] not | found] +—+—+ | | | | YES NO | | | | v v
| [Deduct [Ask whether to transfer | total money to wallet] | from | |
wallet] +—+—+ | | | | y n | | | | v v | [Open wallet Return cart | menu
flow] using cartback() | | | v | [Return to payment loop] | v [Call
choise() and retry or return cart]

Successful wallet payment in the supplied source: - Deducts the total
from wallets[accnum]. - Credits the merchant account balance. - Records
a transaction against the merchant account. - Creates a bill by copying
cart2. - Displays the bill. - Clears cart2. - Returns from pay().

12. BILL GENERATION AND RECEIPT DISPLAY

Bill storage is maintained in bills, keyed by the buyer’s account
number.

The payment function calculates a bill ID from the number of existing
bills for that account, stores a deep copy of cart2 and calls pbill().

[Payment succeeds] | v [Calculate next bill number] | v [Create bill ID
string] | v [Store copy of cart2 in bills[accnum]] | v [Call pbill(bID,
accnum)] | v [Print bill heading] | v [Print account number and bill
number] | v [Print product table] | v [Loop through products in stored
bill] | v [Print name, price and quantity] | v [Add price * quantity to
bill total] | v [Print total] | v [Return to caller]

13. BILLS MENU — Bills()

The main menu choice 4 calls Bills().

[Enter Bills()] | v [Print receipts heading] | v [Ask for account
number] | v [Is account number numeric?] | +—+—+ | | NO YES | | v v
[Invalid] [Convert to integer] | | v v Call [Ask for MPIN] choise() | v
[MPIN numeric?] | +—+—+ | | NO YES | | v v [Invalid] [Does MPINS[accnum]
match?] | +—+—+ | | NO YES | | v v [Incorrect] [Does account have MPIN]
bills?] | +—+—+ | | NO YES | | v v [Print no [Display bill IDs] bills] |
v [Ask for bill ID] | v [Does bill ID exist?] | +—+—+ | | NO YES | | v v
No valid Call pbill() bill path | v Display bill | v Return

14. BANKING MENU

The main menu choice 2 opens the banking menu.

Banking options:

1.  Create Account
2.  Withdraw Money
3.  Transfer Money
4.  Check Balance
5.  Transaction History
6.  Change Pin
7.  Deposit
8.  Exit

Flow:

[Enter banking loop] | v [Display banking menu] | v [Read choice] | v
[Is choice numeric and present in ch?] | +—+—+ | | NO YES | | v v
[Incorrect [Select operation] choice] | | +—-+—-+—-+—-+—-+—-+—-+—-+ | |
| | | | | | | | 1 2 3 4 5 6 7 8 | | | | | | | | | | v v v v v v v v |
create withdraw transfer balance tranis change deposit exit | | | v |
Break banking loop | v [Call choise()] | +–+–+ | | y n | | v v Repeat
Break banking loop banking menu

Each operation returns to the banking menu loop unless it exits or the
user chooses to leave the banking menu.

15. CREATE ACCOUNT — create()

[Enter create()] | v [Ask for name] | v [Is name alphabetic?] | +—+—+ |
| NO YES | | v v [Print [Ask date of birth] error] | | v | [Split date
using /] | | | v | [Convert date parts to integers] | | | v | [Check
three date components] | | | v | [Check age/date restrictions] | | | v |
[Check basic day/month limits] | | | v | [Ask for MPIN] | | | v | [Check
MPIN is digits and length 4] | | | v | [Generate random account number]
| | | v | [Check account number uniqueness] | | | v | [Ask for MPIN
confirmation] | | | v | [Does confirmation match?] | | | +—+—+ | | | |
NO YES | | | | v v | [Print MPIN [Store account data] | mismatch] | | |
v | | [Initialise account balance] | | | | | v | | [Initialise
transaction history] | | | | | v | | [Initialise wallet] | | | | | v | |
[Initialise bills dictionary] | | | | | v | | [Print account details] |
| | +——–+———–+ | v [Return to banking menu]

Account creation validation branches: - Non-alphabetic name: reject and
ask whether to retry. - Invalid date structure or non-integer date part:
reject. - Year later than the source’s allowed cutoff: reject as
underage. - Day/month outside the checks implemented: reject. - Invalid
MPIN: reject. - MPIN confirmation mismatch: reject and offer retry. -
Duplicate random account number: generate another number. - Successful
creation: initialise account-related dictionaries.

16. WITHDRAW MONEY — withdraw()

[Enter withdraw()] | v [Ask account number] | v [Validate numeric
account number] | v [Does account exist in accnums?] | +—+—+ | | NO YES
| | v v [Account [Ask MPIN] not | found] v [MPIN numeric?] | +—+—+ | |
NO YES | | v v [Invalid] [MPIN matches?] | +—+—+ | | NO YES | | v v
[Incorrect] [Store old balance] MPIN | v [Ask withdrawal amount] | v [Is
amount numeric?] | +—+—+ | | NO YES | | v v [Invalid] [Convert to
integer] | v [Amount > 0 and <= old balance?] | +—+—+ | | YES NO | | v v
[Deduct amount] [Insufficient balance/ | zero amount branch] v [Record
transaction] | v [Add withdrawn amount to wallet] | v [Print success] |
v Return to banking menu

17. TRANSFER MONEY — transfer()

[Enter transfer()] | v [Ask sender account number] | v [Validate numeric
account number] | v [Does sender account exist?] | +—+—+ | | NO YES | |
v v [Account [Ask sender MPIN] not | found] v [Validate MPIN] | v [Does
MPIN match?] | +—+—+ | | NO YES | | v v [Incorrect] [Ask transfer
amount] | v [Is amount numeric?] | v [Convert to integer] | v [Amount
positive and within sender balance?] | +—+—+ | | NO YES | | v v
[Insufficient] [Ask recipient account] | v [Validate numeric recipient]
| v [Recipient exists and differs from sender?] | +—+—+ | | NO YES | | v
v [Incorrect] [Credit recipient] | v [Record recipient +Transfer] | v
[Debit sender] | v [Record sender -Transfer] | v [Print success] | v
Return to banking menu

18. CHECK BALANCE — balanse()

[Enter balanse()] | v [Ask account number] | v [Validate numeric account
number] | v [Account exists in MPINS?] | +—+—+ | | NO YES | | v v [Print
[Ask MPIN] not | found] v [MPIN numeric?] | v [MPIN matches?] | +—+—+ |
| NO YES | | v v [Incorrect] [Display balance] | | +————+ | v Return to
banking menu

19. TRANSACTION HISTORY — tranis()

[Enter tranis()] | v [Ask account number] | v [Validate numeric account
number] | v [Does account exist?] | +—+—+ | | NO YES | | v v [Account
[Ask MPIN] not | found] v [Validate MPIN] | v [Does MPIN match?] | +—+—+
| | NO YES | | v v [Incorrect] [Print transaction heading] | v [Is
history empty?] | +—+—+ | | YES NO | | v v [Print no [Loop through
transactions] records] | v [Check transaction type] | +—————-+—————-+ |
| | Deposit Withdraw Transfer +/- | | | v v v Print record Print record
Print record | | | +—————-+—————-+ | v Return to banking menu

Each transaction record is stored as a tuple containing signed amount,
balance and transaction type. The function displays records according to
their type.

20. CHANGE MPIN — change()

[Enter change()] | v [Ask account number] | v [Validate numeric account
number] | v [Does account exist in MPINS?] | +—+—+ | | NO YES | | v v
[Account [Ask current MPIN] not | found] v [Validate current MPIN] | v
[Does current MPIN match?] | +—+—+ | | NO YES | | v v [Incorrect] [Ask
new MPIN] | v [Validate digits and length] | v [Ask confirmation] | v
[Validate confirmation] | v [Do both MPINs match?] | +—+—+ | | NO YES |
| v v [Print mismatch] [Update MPINS] | v [Print success] | v Return to
banking menu

21. DEPOSIT — deposit()

[Enter deposit()] | v [Ask account number] | v [Validate numeric account
number] | v [Does account exist?] | +—+—+ | | NO YES | | v v [Account
[Ask MPIN] not | found] v [Validate MPIN] | v [Does MPIN match?] | +—+—+
| | NO YES | | v v [Incorrect] [Ask deposit amount] | v [Validate
numeric amount] | v [Convert to integer] | v [Is amount > 0?] | +—+—+ |
| NO YES | | v v [Invalid] [Add to balance] | v [Record deposit] | v
[Print success] | v Return to banking menu

22. WALLET MENU

The main menu choice 3 opens the wallet submenu:

1.  Check Wallet
2.  Add money
3.  Exit

[Enter wallet submenu loop] | v [Display wallet menu] | v [Read choice]
| +—+—+—+ | | | 1 2 3 | | | v v v check() wallet() Break wallet loop | |
+—+—+ | v Return to wallet menu loop

Invalid wallet menu choice: - Print invalid input. - Call choise(). - If
yes, continue wallet menu. - If no, restore every product in cart2,
clear cart2 and break wallet loop.

23. CHECK WALLET — check()

[Enter check()] | v [Ask account number] | v [Validate numeric account
number] | v [Does account exist in wallets?] | +—+—+ | | NO YES | | v v
[Wallet [Display wallet balance] not | found] v Return to wallet menu

On invalid input or missing wallet, the function calls choise(): - y:
ask again. - n: call cartback(cart2) and return.

24. ADD MONEY TO WALLET — wallet()

[Enter wallet()] | v [Ask bank account number] | v [Validate numeric
account number] | v [Does account exist in accnums?] | +—+—+ | | NO YES
| | v v [Account [Ask MPIN] not | found] v [Validate MPIN] | v [Does
MPIN match?] | +—+—+ | | NO YES | | v v [Incorrect] [Store bank balance]
| v [Ask amount to add] | v [Validate numeric amount] | v [Is amount
positive and not greater than bank balance?] | +—+—+ | | NO YES | | v v
[Insufficient/ [Deduct from bank] invalid] | v [Record withdrawal] | v
[Credit wallet] | v [Print success] | v Return to wallet menu

25. SHARED CONTINUATION FUNCTION — choise()

The choise() function is used throughout the program.

[Call choise()] | v [Ask “Do you want to continue? (y/n)”] | +—+—+——+ |
| | y n Other | | | v v v Return Return Print invalid input True False |
v Ask again

The caller decides what continuing or cancelling means. Depending on
where choise() is called, True may retry an input, repeat a menu or
retry an action. False may return from a function, restore the cart or
exit a menu.

26. TRANSACTION HISTORY HELPER — transhistory()

The function transhistory(accnum, amount, sign, type) writes a
transaction record into transhistry for the specified account.

Inputs: accnum - account number amount - transaction amount sign -
positive or negative multiplier type - transaction description

Stored tuple: (sign * amount, balance[accnum], type)

The transaction key is generated from the current number of records plus
one.

27. PRODUCT AND ACCOUNT DATA INITIALISATION

The source creates product dictionaries before entering the main menu.

Product categories and IDs: Groceries: G001 through G012 Devices: D001
through D010 Sports: S001 through S010 Toys: T001 through T010
Accessories:A001 through A010

Each product stores: name price stock

The source also preloads two account records: - A Python Mart merchant
account. - A sample customer account.

The merchant account number is assigned to taccnum. The customer
account, MPIN, balance, wallet, transaction history and bill data are
initialised in the global dictionaries.

28. EXIT AND CART CLEANUP PATHS

There are several ways the program can leave a shopping flow:

A. Finish shopping and pay: - Payment succeeds. - Bill is created. -
Cart is cleared.

B. Decline to proceed: - cartback(cart2) restores stock. - cart2 is
cleared.

C. Invalid menu choice followed by “n”: - The main loop restores stock
for cart items. - cart2 is cleared. - Main loop ends.

D. Wallet submenu invalid choice followed by “n”: - The source restores
stock for cart items. - cart2 is cleared. - Wallet submenu ends.

E. Payment failure or cancellation: - Several payment branches call
cartback(cart2). - This restores stock and clears the cart.

F. Main menu EXIT: - Prints “Come back again!!!!”. - Breaks the main
loop.

29. SOURCE-BASED IMPLEMENTATION NOTES

The following points describe important details visible in the supplied
code. They are not new features; they are items to be aware of when
maintaining or debugging the current implementation.

1.  Terminal interface: The program uses input() and print(). It does
    not currently contain a graphical user interface.

2.  Runtime-only data: Accounts, balances, products, stock, carts and
    bills are stored in in-memory Python variables. The supplied file
    does not save them to JSON or another persistent database.
    Restarting the program reinitialises the data from the source.

3.  Transaction history naming: The dictionary is named transhistry in
    the source. The helper function is named transhistory(). The
    different spellings are present in the code.

4.  Account creation date checks: The code checks date components and
    some month/day limits, but it is not a complete calendar-date
    validator. It does not fully validate every month-specific day count
    or leap-year rule.

5.  MPIN confirmation in create(): During confirmation, the code checks
    MPIN.isdigit() rather than checking check.isdigit(). The
    confirmation value is still checked for length and equality later,
    but the digit validation is applied to the original MPIN.

6.  Withdrawal zero-amount branch: withdraw() converts amount to an
    integer, then compares amount to the string “0”. That comparison
    cannot be true after conversion. A zero withdrawal therefore falls
    through to the other failure branch.

7.  Bill ID generation: The payment code has two independent conditions
    for bill IDs (<10 and <100). The second condition also matches
    values below 10. There is no explicit branch for IDs of 100 or more,
    so bID may not be assigned for those values.

8.  Payment accounting: The account-transfer and wallet-payment branches
    do not all perform the same set of buyer-side, merchant-side and
    transaction-history updates. Review each path independently before
    treating the accounting as complete.

9.  Payment choice 3: The payment menu prints a Quit option, but the
    function has no explicit choice == “3” branch.

10. Category code repetition: The five category functions share a very
    similar structure. A future refactor could use one shared category
    function that receives the relevant product dictionary, but the
    current source has separate functions.

11. Cart stock handling: Stock is reduced when an item is added to
    cart2. Cancellation paths use cartback() to restore quantities. Any
    new exit or error path should be checked to ensure reserved stock is
    not left reduced accidentally.

12. Account security: MPIN values are stored as plain strings in program
    dictionaries and are displayed during account creation. This is a
    learning project, not a secure banking system.

13. Account and bill validation: Some paths access dictionary keys after
    taking user input. Missing or unexpected account/bill IDs should be
    handled carefully to avoid KeyError exceptions.

14. Python version: Several f-strings use quote syntax supported by
    newer Python versions. If running on an older Python version, those
    expressions may need different quote delimiters.

15. RECOMMENDED TESTING CHECKLIST

    Main menu: [ ] BUY opens the category menu. [ ] BANK opens the
    banking menu. [ ] WALLET opens the wallet menu. [ ] BILLS opens
    receipt lookup. [ ] EXIT ends the main loop. [ ] Invalid choices
    follow the continue/cancel branch.

Shopping: [ ] Each of the five categories displays its products. [ ]
Valid product IDs can be added. [ ] Unknown product IDs are rejected. [
] Multiple product IDs separated by commas are processed. [ ] Repeated
product IDs increase quantity only while stock is available. [ ] Cart
total uses price multiplied by quantity. [ ] Check Cart returns to
category selection. [ ] Cancel shopping restores stock. [ ] Finish
shopping opens payment confirmation.

Payment: [ ] Account payment validates account and MPIN. [ ]
Insufficient bank funds follow the wallet fallback. [ ] Wallet payment
checks available funds. [ ] Payment success creates a bill. [ ] Bill
displays the correct products and total. [ ] Cart is cleared after
successful payment. [ ] Cancellation restores reserved stock. [ ]
Payment choice 3 is tested because it has no explicit branch.

Banking: [ ] Account creation validates name, date and MPIN. [ ]
Duplicate account numbers are regenerated. [ ] Deposit increases
balance. [ ] Withdrawal decreases balance and adds the amount to wallet.
[ ] Transfer updates sender and recipient balances. [ ] Balance lookup
requires the correct MPIN. [ ] Transaction history displays stored
records. [ ] MPIN change updates the stored MPIN.

Wallet: [ ] Wallet balance can be checked. [ ] Adding money reduces bank
balance. [ ] Adding money increases wallet balance. [ ] Insufficient
bank balance is rejected. [ ] Wallet payment reduces wallet balance.

Bills: [ ] Account and MPIN are checked. [ ] Existing bill IDs are
displayed. [ ] A valid bill ID opens the correct bill. [ ] Invalid or
missing bill IDs are handled safely.

31. END-TO-END PROGRAM FLOW SUMMARY

[Start] | v [Import libraries] | v [Define banking, shopping, wallet,
bill and helper functions] | v [Initialise products and sample account
data] | v [Main menu loop] | +—- BUY | | | v | Select category | | | v |
Add products to cart | | | v | Check cart / finish shopping | | | +—-
Cancel -> Restore stock -> Clear cart | | | +—- Proceed -> Payment | | |
+—- Account transfer | | | +—- Wallet payment | | | +—-
Cancellation/failure | | | v | Bill creation on successful payment | +—-
BANK | | | +—- Create account | +—- Withdraw | +—- Transfer | +—- Check
balance | +—- Transaction history | +—- Change MPIN | +—- Deposit | +—-
Exit banking menu | +—- WALLET | | | +—- Check wallet | +—- Add money |
+—- Exit wallet menu | +—- BILLS | | | +—- Authenticate account | +—-
Select bill ID | +—- Display receipt | +—- EXIT | v [Print goodbye] | v
[End]

YTHON MART — EXTENDED TECHNICAL DOCUMENTATION APPEND-READY SUPPLEMENT
TO THE MAIN README ================================================

HOW TO USE THIS SUPPLEMENT

This document is an extension to Python_Mart_README_and_Flowcharts.txt.
It adds deeper explanations of the actual program’s data flow, state
changes, function responsibilities, user journeys, decision branches and
test cases.

The explanations below are based on the supplied Python Mart.py source.
Where a behaviour is a limitation or defect in the source, it is
identified as such rather than being described as an intended feature.

32. ARCHITECTURE AND RESPONSIBILITY OF EACH PROGRAM AREA

Python Mart is written as a procedural Python program. Its behaviour is
organised around functions and shared global dictionaries rather than
classes or separate database objects.

The program can be understood as five connected areas:

32.1 Main application controller The final main while loop acts as the
controller. It displays the application menu, accepts the user’s choice
and calls the relevant subsystem. It is responsible for deciding whether
the program should continue running or stop.

32.2 Banking subsystem The banking functions operate on account numbers,
MPINs, balances and transaction records. They perform account creation,
deposits, withdrawals, transfers, balance enquiries, transaction-history
display and MPIN changes.

32.3 Shopping subsystem The buy() function controls category navigation.
The category functions display products and add selected quantities to
the shared cart2 dictionary. The shopping subsystem also calculates the
cart total and decides whether to continue shopping or proceed to
payment.

32.4 Wallet subsystem The wallet functions allow the user to check the
wallet balance and move funds from a bank balance into the wallet. The
payment function can also deduct the shopping total from a wallet.

32.5 Billing and transaction support The transhistory() helper records
financial activity. The pbill() function displays a stored receipt. The
cartback() function restores product stock when a cart is abandoned by
the relevant cancellation path.

These areas are connected through shared variables. For example, a
successful shopping payment can change the buyer’s wallet or bank
balance, the merchant account balance, transaction history, the bills
dictionary and the cart.

33. GLOBAL DATA FLOW AND SHARED STATE

The program’s functions do not receive every piece of information as an
argument. Many functions read and modify global dictionaries directly.

The following table describes the principal shared state.

Variable: accounts Purpose: Stores the relationship between a user’s
name and date-of-birth tuple and the account number assigned to that
user. Typical key: (name, date_of_birth) Typical value: integer account
number Changed by: create()

Variable: MPINS Purpose: Stores the MPIN associated with an account
number. Typical key: account number Typical value: four-character
numeric string Changed by: create(), change()

Variable: accnums Purpose: Keeps a list of account numbers used by
account-related functions to check whether an account exists. Typical
item: integer account number Changed by: create()

Variable: balance Purpose: Stores the bank balance for each account.
Typical key: account number Typical value: integer balance Changed by:
create(), deposit(), withdraw(), transfer(), wallet(), pay()

Variable: transhistry Purpose: Stores the transaction records associated
with each account. Typical key: account number Typical value: dictionary
of numbered transaction tuples Changed by: create(), transhistory() when
called by financial operations

Variable: wallets Purpose: Stores the wallet balance associated with an
account. Typical key: account number Typical value: integer wallet
balance Changed by: create(), withdraw(), wallet(), pay()

Variable: bills Purpose: Stores the shopping bills associated with an
account. Typical key: buyer account number Typical value: dictionary of
bill IDs and copied cart contents Changed by: create(), pay()

Variable: cart2 Purpose: Stores the current shopping cart. Typical key:
product ID Typical value: dictionary containing product name, price and
quantity Changed by: Groceries(), Devices(), Sports(), Toys(),
Accessories(), cartback() and pay()

Variable: cartov Purpose: Stores the stock quantity recorded when a
product is first added to the cart during the current cart lifecycle.
Typical key: product ID Typical value: stock quantity Changed by: the
five category functions

Variable: groceries, devices, sports, toys, accessories Purpose: Store
the product catalogue for each category. Typical key: product ID Typical
value: dictionary containing name, price and stock Changed by: category
functions and cartback()

Variable: taccnum Purpose: Identifies the merchant account used by the
payment logic. Used by: pay()

The use of global state makes it possible for separate functions to
update the same account, cart or product without passing the dictionary
through every function call. It also means that a change made in one
function can affect later menu operations.

34. PRODUCT RECORD STRUCTURE

Each product category follows the same general record structure.

Example structure:

products = { “G001”: { “name”: “Aashirvaad Atta 5kg”, “price”: 265,
“stock”: 18 } }

The product ID is the dictionary key. The value is another dictionary
containing three fields.

34.1 Product ID The product ID uniquely identifies the product within
the catalogue. The first letter indicates its category in the current
program: G = Groceries D = Devices S = Sports T = Toys A = Accessories

34.2 Product name The name is displayed in the category table, cart and
bill.

34.3 Product price The price is used to calculate the cart total and
receipt total.

34.4 Product stock The stock field represents the quantity currently
available in the category dictionary. When a product is added to the
cart, stock is decreased immediately. When the cart is restored through
cartback(), the quantity is added back.

35. CART RECORD STRUCTURE

The active shopping cart is stored in cart2.

A cart entry has this conceptual structure:

cart2 = { “G001”: { “name”: “Aashirvaad Atta 5kg”, “price”: 265,
“stock”: 2 } }

In this structure: - “G001” is the product ID. - “name” is the product
name copied from the catalogue. - “price” is the product price copied
from the catalogue. - “stock” is used as the quantity in the cart.

Although the field is called “stock”, inside cart2 it represents the
quantity selected by the customer, not the remaining catalogue stock.

This distinction is important: Catalogue product stock = quantity still
available for selection. Cart product stock = quantity selected by the
customer.

For example, if the catalogue initially contains 18 units and the user
adds 2 units: Catalogue stock becomes 16. Cart quantity becomes 2.

The cart total for this item is: price multiplied by cart quantity 265
multiplied by 2 530

36. CART LIFECYCLE — DETAILED STATE TRANSITIONS

A cart passes through several possible states during shopping.

STATE 1 — EMPTY cart2 contains no product entries.

STATE 2 — PRODUCT ADDED A valid product ID is selected. The category
function creates a cart entry with quantity 1 and decreases the
catalogue stock by 1.

STATE 3 — QUANTITY INCREASED The same product ID is selected again. If
catalogue stock is greater than zero, the cart quantity is increased by
1 and catalogue stock is decreased by 1.

STATE 4 — CART REVIEW The program loops through cart2, displays each
entry and calculates the total from price multiplied by quantity.

STATE 5A — SHOPPING CONTINUES The user returns to category selection.
Existing cart entries remain in cart2 and can be increased by further
selections.

STATE 5B — PAYMENT STARTED The total and cart2 are passed to pay(total,
cart2).

STATE 5C — CART CANCELLED cartback(cart2) loops through the cart,
restores the catalogue quantities and clears cart2.

STATE 6A — PAYMENT COMPLETED The payment function copies cart2 into
bills, displays the bill and clears cart2.

STATE 6B — PAYMENT ABANDONED The relevant cancellation path calls
cartback(), restoring stock and clearing cart2.

The cart is therefore not simply a list of products. It is connected to
the live stock values, payment process and bill-generation process.

37. DETAILED PRODUCT-SELECTION ALGORITHM

Each category function follows the same algorithm, with a different
product dictionary.

Step 1: Print a separator and a formatted product table.

Step 2: Loop through the selected category dictionary.

Step 3: For each product, display: - Product ID - Product name - Price -
Available stock

Step 4: Ask the user to enter one or more product IDs separated by
commas.

Step 5: Split the input string using the comma character. This produces
a list of individual product ID strings.

Step 6: Loop through the entered IDs.

Step 7: Remove leading and trailing whitespace from each ID using
strip().

Step 8: Check whether the ID exists in the selected category dictionary.

Step 9: If the ID does not exist, print the not-found message and
continue to the next entered ID.

Step 10: If the ID exists, check whether it is already present in cart2.

Step 11: If it is not in cart2: - Record its current catalogue stock in
cartov if it is not already recorded there. - Create a cart entry. -
Copy the product name and price. - Set cart quantity to 1. - Decrease
catalogue stock by 1.

Step 12: If it is already in cart2: - Check whether catalogue stock is
greater than zero. - If stock is available, increase cart quantity
by 1. - Decrease catalogue stock by 1. - If no stock remains, print the
out-of-stock warning.

Step 13: After processing the entered IDs, ask whether the user wants to
add more.

Step 14: If the response is y, reset the warning flags in done and
repeat product selection.

Step 15: If the response is n, display the cart, calculate the total and
return to buy().

Step 16: If the response is neither y nor n, enter the validation loop
and ask again.

38. WHY THE DONE DICTIONARY IS USED

Each category function creates a local dictionary named done.

The dictionary is used to control repeated out-of-stock messages during
a product-selection cycle.

When the user attempts to add a product whose stock has reached zero: -
The function checks the done dictionary for that product ID. - If the
warning has not yet been marked, the function prints the out-of-stock
message. - The product ID is marked as handled in done. - Further
attempts during the same cycle do not repeatedly print the same warning.

When the user chooses to add more products, the function loops through
done and resets the stored warning flags.

This dictionary is local to the category function. It is not the product
catalogue, cart or permanent stock record.

39. DETAILED BANK ACCOUNT DATA INITIALISATION

When create() successfully creates an account, it initialises several
dictionaries and lists so that later functions can use the account.

The account creation process performs these data updates:

1.  Store the user’s account number in accounts using the user’s name
    and date of birth tuple as the key.

2.  Store the MPIN in MPINS using the generated account number as the
    key.

3.  Append the generated account number to accnums.

4.  Create a balance entry with an initial value of zero.

5.  Create an empty transaction-history dictionary for the new account.

6.  Create a wallet entry with an initial value of zero.

7.  Create an empty bills dictionary for the new account.

This initialisation is important because several later functions expect
the account number to exist in these dictionaries.

40. ACCOUNT NUMBER GENERATION

The source uses random.randrange() to generate an account number.

The lower boundary is 10 ** 10 and the upper boundary is 10 ** 11 - 1.
The upper boundary passed to randrange() is excluded.

The generated value is checked against accnums: - If the generated
number is already present, another number is generated. - If it is not
present, the program continues with MPIN creation.

The generated account number is stored as an integer in the account
dictionaries and list. User input is first collected as a string and is
converted to an integer after numeric validation in many account
operations.

41. DETAILED FINANCIAL OPERATION: DEPOSIT

Deposit changes the bank balance and records the operation.

Before the update: old balance = balance[accnum]

After a valid positive deposit: new balance = old balance + amount

The transaction helper is called with: account number amount positive
sign “Deposit” transaction type

The transaction record therefore stores the positive amount, the updated
balance and the transaction type.

The deposit function does not add the deposited amount to the wallet. It
increases the bank balance only.

42. DETAILED FINANCIAL OPERATION: WITHDRAWAL

Withdrawal changes both the bank balance and wallet balance in the
supplied implementation.

The function first stores the old bank balance in obalance.

For an amount that is positive and does not exceed obalance: new bank
balance = old bank balance - amount

Then: - A negative transaction is recorded for the bank account. - The
amount is added to wallets[accnum]. - A success message is displayed.

Thus, the withdrawal operation in this program also moves the withdrawn
amount into the user’s wallet.

This is a specific behaviour of the current Python Mart implementation.
It should not be confused with a withdrawal that simply removes money
from the application.

43. DETAILED FINANCIAL OPERATION: TRANSFER

The transfer function requires two different account numbers.

Sender: The account from which the amount is deducted.

Recipient: The account to which the amount is credited.

The source follows this sequence:

1.  Ask for sender account number.
2.  Validate that the input contains digits.
3.  Convert it to an integer.
4.  Check that it exists in accnums.
5.  Ask for the sender’s MPIN.
6.  Compare the entered MPIN with MPINS[sender].
7.  Ask for the transfer amount.
8.  Validate that the amount is numeric.
9.  Convert the amount to an integer.
10. Check that the amount is positive and does not exceed the sender’s
    available bank balance.
11. Ask for the recipient account number.
12. Validate that the recipient input is numeric.
13. Convert it to an integer.
14. Check that the recipient exists in accnums.
15. Check that the recipient is not the sender.
16. Increase the recipient balance.
17. Record a positive transfer transaction for the recipient.
18. Decrease the sender balance.
19. Record a negative transfer transaction for the sender.
20. Print the transfer-success message.

The order of operations is significant because the transaction helper
stores the balance at the time it is called. The recipient transaction
is recorded after the recipient balance is increased. The sender
transaction is recorded after the sender balance is decreased.

44. DETAILED WALLET FUND MOVEMENT

The wallet is a separate balance from the bank account balance.

The wallet() function moves money from the bank account to the wallet.

For a valid amount: new bank balance = old bank balance - amount new
wallet balance = old wallet balance + amount

The source records the bank-side operation as a withdrawal. The wallet
increase is performed through the wallets dictionary.

The check() function only displays the wallet balance after checking
that the account number exists in wallets.

The wallet does not use a separate MPIN check in check(). The function
asks for an account number and checks whether it is a key in wallets.

45. TRANSACTION RECORD FORMAT AND INTERPRETATION

The transaction history dictionary is structured by account number.

Conceptual structure:

transhistry = { account_number: { 1: (signed_amount,
balance_after_transaction, transaction_type), 2: (signed_amount,
balance_after_transaction, transaction_type) } }

The first element of each tuple is signed: Positive amount: Money
credited to the account in that transaction record.

Negative amount: Money debited from the account in that transaction
record.

The second element is the account balance recorded by the helper at the
time the transaction is added.

The third element is a text label such as: Deposit Withdraw +Transfer
-Transfer

The transaction-history display function checks the transaction type and
prints records using different spacing for the supported labels.

46. BILL STORAGE AND CART SNAPSHOT

When a bill is created, the source uses copy.deepcopy(cart2).

This is important because cart2 is later cleared after payment.

A normal reference to cart2 would point to the same mutable dictionary.
If that shared dictionary were cleared, the stored bill could also lose
its contents.

copy.deepcopy() creates a separate nested copy of the cart structure.
The stored bill therefore retains the product information and quantities
even after the active cart is cleared.

Conceptual process:

Active cart2 | v copy.deepcopy(cart2) | v Store copied dictionary in
bills[accnum][bill_id] | v Display copied bill | v Clear active cart2

The bill is stored under the buyer account number and a generated bill
ID.

47. RECEIPT DISPLAY — pbill()

pbill(bID, accnum) receives: bID: The bill ID to display.

accnum: The account number associated with the bill.

The function: 1. Prints a separator. 2. Prints the bill heading. 3.
Prints the account number. 4. Prints the bill number. 5. Prints the
product-table headings. 6. Sets the serial number to 1. 7. Sets the bill
total to zero. 8. Loops through the products in bills[accnum][bID]. 9.
Prints each product’s name, price and quantity. 10. Adds price
multiplied by quantity to the total. 11. Prints the final total. 12.
Returns False.

The bill total is recalculated from the stored product records rather
than being read from a separately stored total field.

48. COMPLETE CUSTOMER JOURNEY — ACCOUNT CREATION TO PURCHASE

The following scenario connects several separate program functions.

Stage 1 — Account creation The user selects BANK from the main menu. The
user selects Create Account. create() validates the name, date of birth
and MPIN. A unique account number is generated. Account-related
dictionaries are initialised.

Stage 2 — Adding money to the bank account The user selects Deposit.
deposit() asks for the account number and MPIN. The user enters a
positive amount. The bank balance increases. A deposit transaction is
recorded.

Stage 3 — Shopping The user returns to the main menu. The user selects
BUY. buy() displays the five product categories. The user opens one or
more categories. The selected products are added to cart2. Catalogue
stock decreases as quantities are reserved.

Stage 4 — Cart review The user selects Check Cart or Finish Shopping.
The cart entries are displayed. The total is calculated by multiplying
each product’s price by its selected quantity and adding the results.

Stage 5 — Payment The user chooses Account Transfer or Wallet Payment.
The payment function checks the relevant account or wallet information.
If the applicable balance is sufficient, the payment path updates the
relevant balances and creates a bill.

Stage 6 — Receipt The bill is stored as a deep copy of cart2. pbill()
displays the bill. cart2 is cleared after successful payment.

Stage 7 — Later bill lookup The user selects BILLS from the main menu.
Bills() asks for the account number and MPIN. The user selects a stored
bill ID. pbill() displays the selected receipt again.

49. COMPLETE CANCELLATION JOURNEY

This scenario explains why cartback() is important.

Stage 1: The user enters BUY.

Stage 2: The user adds products to cart2. Catalogue stock is reduced
immediately.

Stage 3: The user reaches the cart review or payment stage.

Stage 4: The user decides not to proceed, or a relevant payment branch
returns the cart through cartback().

Stage 5: cartback() loops through the cart entries.

Stage 6: It checks the first character of each product ID to identify
the correct category dictionary.

Stage 7: It adds the cart quantity back to the catalogue stock.

Stage 8: It clears cart2.

Result: The products are no longer reserved in the active cart and the
catalogue stock is restored for the next shopping attempt.

50. FUNCTION CALL RELATIONSHIPS

The following list summarises which functions call or depend on other
functions in the source.

Main program: Calls: buy() Bills() wallet-related submenu functions
banking-related functions choise() p()

buy(): Calls: Groceries() Devices() Sports() Toys() Accessories() pay()
cartback() p()

Category functions: Use: p() cart2 cartov the corresponding product
dictionary

pay(): Calls: choise() cartback() wallet() p() pbill() transhistory()

Bills(): Calls: choise() pbill()

pbill(): Uses: bills p()

Banking functions: Use: choise() transhistory() where a transaction is
recorded

withdraw(): Calls: transhistory() choise()

transfer(): Calls: transhistory() choise()

deposit(): Calls: transhistory() choise()

wallet(): Calls: transhistory() choise()

change(), balanse(), tranis(), create(): Use: choise() for relevant
retry/cancellation paths

cartback(): Uses: product dictionaries cart2

51. INPUT VALIDATION PATTERNS USED IN THE PROGRAM

The source uses several repeated validation patterns.

51.1 Numeric validation Many account-number and amount inputs are first
read as strings. The program checks isdigit() before converting them to
integers.

51.2 Menu validation Menu choices are compared against allowed string
values.

51.3 Confirmation validation The program uses y/n responses for retry,
continue or cancellation decisions. choise() centralises one common
confirmation loop.

51.4 MPIN validation The MPIN is stored as a string. The source checks
whether the input contains digits and, in account creation and MPIN
change, checks that the length is four.

51.5 Account existence validation Account numbers are checked against
accnums or against a relevant dictionary such as MPINS or wallets.

51.6 Stock validation A product can be added only if the corresponding
catalogue stock is greater than zero when the product is already in the
cart. A first selection creates the cart entry and decreases stock in
the category function.

52. RETURN VALUES AND CONTROL FLOW

The source frequently returns False from functions after completing an
operation or choosing a cancellation path.

Some functions return False directly. cartback() returns a pair
containing False and cart2. Some payment branches return the result of
cartback(). The buy() function calls pay() and then returns False.

The main loops generally do not use these return values to determine the
next main-menu selection. Instead, they continue or break based on their
own while-loop conditions and user choices.

This means that return values are not used consistently as a formal
status system throughout the program. The actual control flow is
primarily controlled by return statements, break statements and continue
statements inside the functions and menu loops.

53. IMPORTANT DIFFERENCES BETWEEN SIMILAR OPERATIONS

Deposit versus wallet funding: deposit() increases the bank balance
using an external deposit operation in the program’s model. wallet()
decreases the bank balance and increases the wallet balance.

Withdrawal versus wallet funding: withdraw() decreases the bank balance
and adds the withdrawn amount to the wallet. wallet() also decreases the
bank balance and increases the wallet, but it is a separately named
wallet-funding function.

Bank transfer versus shopping payment: transfer() asks for a recipient
account number and moves funds between two user accounts. pay() uses the
configured merchant account taccnum for shopping payment.

Check balance versus check wallet: balanse() authenticates with account
number and MPIN before displaying the bank balance. check() asks for the
wallet account number and displays the wallet balance if the account is
present in wallets.

Transaction history versus bills: tranis() displays financial
transaction records. Bills() displays stored shopping receipts.

54. EDGE CASES TO INCLUDE IN TESTING

The following cases are useful when testing the actual program.

Account creation: - Empty name. - Name containing digits. - Name
containing spaces. - Date with too few components. - Date with too many
components. - Date containing non-numeric components. - Day below the
allowed minimum. - Day above 31. - Month below 1 or above 12. - February
date beyond the source’s check. - Year below 1900. - Year later than the
fixed cutoff in the source. - MPIN containing letters. - MPIN shorter
than four digits. - MPIN longer than four digits. - MPIN confirmation
mismatch.

Shopping: - Product ID in uppercase. - Product ID with surrounding
spaces. - Product ID not present in the chosen category. - Multiple IDs
separated by commas. - Repeated ID in the same input. - Product with one
unit remaining. - Product with zero stock. - Empty cart. - Cart with one
product. - Cart with products from several categories. - Invalid
add-more response.

Payment: - Invalid payment choice. - Account number containing
letters. - Account number that does not exist. - Incorrect MPIN. - Exact
bank balance equal to total. - Bank balance greater than total. - Bank
balance less than total. - Wallet balance equal to total. - Wallet
balance greater than total. - Wallet balance less than total. - User
declines wallet fallback. - User accepts wallet fallback. - User cancels
the payment process. - Empty cart passed to payment.

Banking: - Deposit zero. - Deposit a negative-looking input. - Deposit
letters. - Withdraw zero. - Withdraw more than the balance. - Transfer
to a nonexistent account. - Transfer to the same account. - Transfer an
amount equal to the balance. - Transfer more than the balance. -
Incorrect MPIN. - Empty transaction history. - Change MPIN with a
mismatched confirmation.

Wallet: - Check a wallet that exists. - Check an account without a
wallet entry. - Add zero. - Add more than the bank balance. - Add
exactly the bank balance. - Enter a non-numeric amount.

Bills: - Look up an account with stored bills. - Look up an account
without a bills entry. - Look up an account with an empty bills
dictionary. - Enter an existing bill ID. - Enter a nonexistent bill
ID. - Enter a nonexistent account number.

55. MAINTENANCE AND DEBUGGING GUIDE

When debugging Python Mart, inspect the state that belongs to the
operation being tested.

For a shopping issue, inspect: - The relevant product dictionary. -
cart2. - cartov. - The total calculated in buy() or the category
function.

For a banking issue, inspect: - accnums. - MPINS. - balance. -
transhistry.

For a wallet issue, inspect: - balance. - wallets.

For a bill issue, inspect: - bills. - cart2 before payment. - The
generated bill ID. - The copied cart stored in bills.

For a transfer issue, inspect: - Sender balance before and after. -
Recipient balance before and after. - Both transaction-history entries.

A useful debugging method is to record the values immediately before and
after a state-changing operation. This makes it easier to identify
whether the issue occurs during validation, calculation, dictionary
update or output.

56. RECOMMENDED FUTURE IMPROVEMENTS — SEPARATE FROM CURRENT FEATURES

The following are possible improvements. They are not features that
should be assumed to exist in the supplied Python Mart.py file.

A. Persistent storage Save accounts, balances, wallets, product stock,
transaction history and bills to JSON or a database so that data
survives program restarts.

B. Stronger input validation Use a complete date validator and
consistently check every dictionary key before accessing it.

C. Centralised authentication Reuse one account-authentication function
rather than repeating account number and MPIN validation in many banking
functions.

D. Consistent return statuses Return clear status values for success,
cancellation and failure instead of using a mixture of False and tuples.

E. Payment consistency Ensure every successful payment updates the
buyer, merchant, wallet and transaction records consistently.

F. Payment choice handling Add an explicit action for the Quit option
shown in the payment menu.

G. Bill ID generation Use one mutually exclusive formatting decision or
a consistent formatting expression so that every bill number has a
defined ID.

H. Product category abstraction Replace repeated category logic with a
shared function that accepts a category dictionary and category label.

I. Cart operations Separate adding an item, removing an item, changing
quantity, calculating the total and restoring stock into clearly named
functions.

J. User interface A graphical interface could be added while retaining
the existing banking, shopping and billing logic as separate application
services.

K. Security Do not store or display real banking credentials. A learning
simulation should use fictional accounts and should not be used for
actual financial activity.

57. FINAL TECHNICAL SUMMARY

Python Mart is a procedural, menu-driven application in which shopping
and banking operations interact through shared dictionaries.

The shopping process begins at the main menu and moves through category
selection, product selection, cart management, payment and bill
generation. The banking process begins at the banking submenu and moves
through account authentication, financial validation, balance updates
and transaction recording. The wallet process connects bank balances
with a separate wallet balance. The bill process preserves a copy of the
cart so that receipts can be displayed after the active cart is cleared.

The most important shared data structures are: accounts MPINS accnums
balance transhistry wallets bills groceries devices sports toys
accessories cart2 cartov

The most important control functions are: buy() pay() cartback()
choise() transhistory() pbill()

The most important banking functions are: create() withdraw() transfer()
change() balanse() deposit() tranis()

The most important shopping functions are: Groceries() Devices()
Sports() Toys() Accessories()

The wallet and receipt functions are: wallet() check() Bills() pbill()

Together, these functions form the complete runtime flow of the supplied
Python Mart program.

END OF EXTENDED SUPPLEMENT
