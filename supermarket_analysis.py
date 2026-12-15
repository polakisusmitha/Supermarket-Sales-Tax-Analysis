file = open(r"C:\Users\polak\OneDrive\Documents\Desktop\Supermarket_Sales_Tax_Analysis\Dataset\supermarket_sales.csv", "r")

import csv

file = open(r"C:\Users\polak\OneDrive\Documents\Desktop\Supermarket_Sales_Tax_Analysis\Dataset\supermarket_sales.csv", "r")

data = csv.reader(file)

total_sales = 0
total_gst = 0
total_revenue = 0
total_quantity = 0

highest_sales = 0
highest_product = ""

lowest_sales = 999999
lowest_product = ""

total_bills = 0

category_sales = {}

category_gst = {}

monthly_sales = {}

next(data)

for row in data:
    if row[0] in ["B001", "B002", "B003", "B004", "B005"]:
        total_sales += float(row[7])
        total_gst += float(row[8])
        total_revenue += float(row[9])
        total_quantity += int(row[4])
        total_bills += 1
        
        category = row[3]
        sales = float(row[7])

        gst = float(row[8])

        if category in category_gst:
            category_gst[category] += gst
        else:
             category_gst[category] = gst

        if category in category_sales:
           category_sales[category] += sales
        else:
           category_sales[category] = sales

        date = row[1]
        month = date[3:5]

        if month in monthly_sales:
            monthly_sales[month] += sales
        else:
            monthly_sales[month] = sales
           
        if float(row[7]) > highest_sales:
           highest_sales = float(row[7])
           highest_product = row[2]
           
        if float(row[7]) < lowest_sales:
           lowest_sales = float(row[7])
           lowest_product = row[2]

print("Total Sales:", total_sales)
print("Total GST:", total_gst)
print("Total Revenue:", total_revenue)
print("Total Quantity:", total_quantity)

print("Highest Selling Product:", highest_product)
print("Highest Sales Amount:", highest_sales)
print("Lowest Selling Product:", lowest_product)
print("Lowest Sales Amount:", lowest_sales)

average_sales = total_sales / total_bills
print("Average Sales:", average_sales)

gst_percentage = (total_gst / total_sales) * 100
print("GST Percentage:", round(gst_percentage, 2), "%")

print("Category-wise Sales:")

for category, sales in category_sales.items():
    print(category, ":", sales)

print("Category-wise GST:")

for category, gst in category_gst.items():
    print(category, ":", gst)

print("Monthly Sales:")

for month, sales in monthly_sales.items():
    print(month, ":", sales)
file.close()

report = open(r"C:\Users\polak\OneDrive\Documents\Desktop\Supermarket_Sales_Tax_Analysis\Final_Report\sales_report.txt", "w")

report.write("SUPERMARKET SALES TAX ANALYSIS REPORT\n")
report.write("-------------------------------------\n")
report.write("Total Sales: " + str(total_sales) + "\n")
report.write("Total GST: " + str(total_gst) + "\n")
report.write("Total Revenue: " + str(total_revenue) + "\n")
report.write("Total Quantity: " + str(total_quantity) + "\n")
report.write("Average Sales: " + str(round(average_sales, 2)) + "\n")
report.write("GST Percentage: " + str(round(gst_percentage, 2)) + "%\n")

report.write("\nHighest Selling Product: " + highest_product + "\n")
report.write("Highest Sales Amount: " + str(highest_sales) + "\n")

report.write("Lowest Selling Product: " + lowest_product + "\n")
report.write("Lowest Sales Amount: " + str(lowest_sales) + "\n")

report.write("\nCATEGORY-WISE SALES\n")

for category, sales in category_sales.items():
    report.write(category + " : " + str(sales) + "\n")

report.write("\nCATEGORY-WISE GST\n")

for category, gst in category_gst.items():
    report.write(category + " : " + str(gst) + "\n")

report.write("\nMONTHLY SALES\n")

for month, sales in monthly_sales.items():
    report.write(month + " : " + str(sales) + "\n")
report.close()

print("Report Created Successfully!")








       

