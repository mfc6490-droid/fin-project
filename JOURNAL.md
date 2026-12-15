# FinTrack Developer Journal

**Important:** Complete these entries as you work. Do not claim that you encountered or fixed a problem unless it actually happened. The assignment requires at least six dated entries spread across the project timeline.

For each entry, write the date and describe:
1. The specific challenge or bug.
2. What you tried while debugging.
3. What you learned.
4. How you resolved it, or why it remains unresolved.

## Entry 1 — Date: 12/2/26

I started the FinTrack project by looking through the starter code my professor provided. I first worked on understanding the Transaction and BudgetTracker classes. I added the constructor information and worked on the to_line() and __str__() methods. I wanted to make sure each transaction could store its date, description, category, and amount correctly.

One thing I had to think about was how to format the transaction information so it could be saved and displayed later. I learned more about how classes and objects help organize a program.

## Entry 2 — Date: 12/3/26

I worked on getting the program to read the transactions.txt file. I used a with open() statement to open the file and used strip() and split() to separate each transaction into its different parts.

I also worked on converting the amount into a float so the program could do calculations with it. This helped me understand how Python reads information from text files and turns it into usable data.

## Entry 3 — Date: 12/6/26

I worked on the category summary feature using dictionaries. The program goes through all the transactions and adds the amounts together based on their category.

I also added the budget feature so the user can enter a spending limit for a category. The program compares the category total with the budget and displays an over-budget warning when necessary. This helped me understand how dictionaries can be used to keep track of different pieces of information.

## Entry 4 — Date: 12/6/26

I worked on the monthly spending matrix. This feature uses a two-dimensional list to organize the transactions by category and month. I used loops to go through the months and categories and calculate the totals.

I also worked on the recursive binary search feature. I had to sort the transactions by date before searching. The recursive function checks the middle transaction and then searches the correct side of the list. I learned how recursion can solve a problem by breaking it into smaller problems.

## Entry 5 — Date: 12/7/26

I worked on the refund matching feature. The goal was to find transactions where a purchase and refund have opposite amounts. I sorted a copy of the transaction list by amount and used a left pointer and a right pointer to look for matching amounts.

I tested this feature using the sample transactions, which included a shoe store purchase and return and a textbook purchase and refund. This helped me understand how the two-pointer technique works without using a nested loop.

## Entry 6 — Date: 12/14/26
-Finished the project!! maybe shouldnt have finished it day its due but im a college student so its okay.
I worked on the saving and loading features so the user could keep their transactions and budget limits between program sessions. I also worked on exporting a report that includes the category summary and monthly matrix.

After working on the different features, I reviewed the menu to make sure each option was connected to the correct method. I also worked on the README file and prepared a list of screenshots needed for the GitHub repository.

This project helped me practice several Python concepts from class, especially classes, dictionaries, lists, loops, recursion, and file handling.