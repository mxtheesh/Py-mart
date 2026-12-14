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

END OF PYTHON MART README
