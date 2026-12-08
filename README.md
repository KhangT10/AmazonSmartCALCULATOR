Video overview: https://youtu.be/w2L7S8TQLg0?si=GKKr2hc_iX6bHZna


What it does

Amazon Smart Calculator is a Python program for Amazon resellers. You can use it before you buy inventory to check whether a product will make money after Amazon takes its cut. I'm building an Amazon arbitrage business myself, and doing this math by hand (or guessing) is how people lose money. This tool helps me, and could help other new sellers, avoid that.

Menu options:

Single Product Calculator: enter the selling price, product cost, referral fee %, FBA fee, shipping, and prep cost. The program shows total expenses, net profit, ROI, profit margin, and a status (GREAT PRODUCT / PROFITABLE / NOT PROFITABLE). It also shows the break-even price, the lowest price you could sell at without losing money.
Bulk Purchase Calculator: the same calculation for a whole batch of units. Shipping is entered as one total and split across the units. It also shows profit per unit.
Product Comparison: enter two products and see which one has the higher profit and which has the higher ROI. These aren't always the same product.
View Saved Products: after any calculation you can save the result. Saved products are written to saved_products.txt so they're still there next time you run the program. This option lists them all and adds up their total profit.
Exit
How to run
python3 app.py


How it works
calculate_profit() does all of the math and returns expenses, profit, ROI, and margin. The single, bulk, and comparison features all call it, so the formulas exist in one place only.
get_number() uses a while loop with try/except to keep asking until the user types a valid number. It removes $, , and % first, so typing $19.99 works.
Product comparison uses a for loop and lists, so the questions aren't written out twice.
Saving and loading use file writing ("a" mode) and file reading, with each line split on commas.
Challenges and how I handled them
Dividing by zero. If the product cost or selling price was 0, calculating ROI or margin crashed the program. I added if/else checks so those cases show 0% instead of crashing.
Bad input crashed the program. Typing $20, a blank line, or a word made float(input()) throw an error and end the program. I wrote get_number(), which loops until the input is valid, cleans out $ and commas, and rejects negative numbers.
Per-unit vs. total costs in bulk orders. I had to decide which costs are per unit and which are totals. Shipping usually arrives as one bill for the whole shipment, so I made it a total and divide it by the number of units. Everything else is per unit.
Repeated code. My first version copied the same profit formulas into three different functions, so fixing a bug meant fixing it three times. I moved the math into one calculate_profit() function that the others call.
Comparison only checked profit. A product can make more dollars but have a worse return on the money you spend. The comparison now reports both.
Saving products. I wanted users to be able to keep results, which was one of the "best outcome" goals in my proposal. I used a plain text file because we learned file reading in class. One bug I found: a comma inside a product name broke the file format, so the program now removes commas from names before saving.
What I didn't get to

My proposal's "best outcome" was a full website with a colorful UI. I prioritized getting the calculations correct and the program crash-proof first, which was my "good outcome." I decided a reliable command-line tool was better than a website that gave wrong numbers. A web version (for example with Flask) would be the next step.

What I learned
How to break a program into functions that each do one job, and how to return several values at once
Input validation with while loops and try/except
Reading and writing files so data stays saved between runs
Testing with edge cases (zero, negative numbers, text instead of numbers) instead of only "normal" numbers
How Amazon's fees actually affect whether a product is worth selling
