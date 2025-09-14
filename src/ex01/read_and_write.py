import csv

def convert(input_file="ds.csv", output_file="ds.tsv"):
    with open(input_file, mode="r") as csv_file:
        reader = csv.reader(csv_file, delimiter=",")
        
        with open(output_file, mode="w", newline="") as tsv_file:
            writer = csv.writer(tsv_file, delimiter="\t")
            
            for row in reader:
                writer.writerow(row)


if __name__ == "__main__":
    convert()
