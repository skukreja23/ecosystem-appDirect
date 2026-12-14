import csv

with open('1797228864972_PRODUCT_SETTING_ATTRIBUTE copy.csv', mode='r') as file:
    csv_reader = csv.reader(file)
    
    for row in csv_reader:
        #Extract the ref_id of products and look only for Infoblox or community supported ones 
        ref_id = row[1]
        if row[-2] in ['Infoblox', 'Community']: 
            with open('filtered_products.csv', mode='a', newline='') as output_file:
                csv_writer = csv.writer(output_file)
                csv_writer.writerow([row[1]])  # Write only the ref_id and the last column (Infoblox or Community) to the new CSV file
