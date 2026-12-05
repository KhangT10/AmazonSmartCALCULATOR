# Status Report

#### Your name

Khang Thach 

#### Your section leader's name

Lavdrim Islami 

#### Project title

AmazonSmartCalc

***

Short answers for the below questions suffice. If you want to alter your plan for your project (and obtain approval for the same), be sure to email your section leader directly!

#### What have you done for your project so far?

I've made an Amazon seller calculator in Python with a menu that loops until the user chooses to exit. It has three features. The Single Product Calculator calculates out net profit, ROI and profit margin from the selling price, product cost, referral fee percentage, FBA fee, shipping and prep costs. The Bulk Purchase Calculator does the same for multiple units and also shows profit per unit. The Product Comparison feature takes two products and shows which one has the higher profit. The program also labels each result as a great buy, profitable or not profitable.

#### What have you not done for your project yet?

I still need to clean up the code. That include making variable names consistent and lowercase, adding colons to the input prompts, making the status messages consistent and formatting the dollar amounts so they always show two decimal places. I also want to test every option with different numbers, including zero and negative values, so I know the results are right. If I have time, I would like the comparison to show which product has the higher ROI, not just the higher profit.

#### What problems, if any, have you encountered?

The main problem was dividing by zero when calculating ROI and margin, since a cost or price of zero would crash the program. I fixed it with if/else checks. Another issue is that the program crashes if the user types something that isn't a number, like a dollar sign or a blank entry. I'm still deciding whether to handle that. In the bulk calculator, I also had to decide which costs are per unit and which are totals. I made shipping a total cost and the other costs per unit.