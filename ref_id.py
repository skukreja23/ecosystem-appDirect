seen= set()

with open('filtered_products.csv', 'r') as f, open('unique_ref_ids.csv', 'w', newline='') as output_file:
    for line in f:
        ref_id = line.strip()
        if ref_id not in seen:
            
            output_file.write(ref_id + '\n')
            seen.add(ref_id)