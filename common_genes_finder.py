# Finds common genes across multiple files in a specified folder.
# User can choose to find genes common to all files or any files.
# The provided data should be tab-delimited.

import sys
from pathlib import Path

folder_path = Path(sys.argv[1])
file_format = sys.argv[2]

is_common_for_all = True if input("Find common genes for all files? (y/n): ").lower() == "y" else False
skip_header = True if input("Skip headers in files? (y/n): ").lower() == "y" else False

files_content = []

for file in folder_path.glob(f"*{file_format}"):
    files_content.append(file.read_text())

target_genes_from_files = [] * len(files_content)

for file_content in files_content:

    lines = file_content.strip().split("\n")

    genes_from_file = []

    start_index = 1 if skip_header else 0
    
    for line in lines[start_index:]:

        line_content = line.strip().split("\t")
        line_content = [item for item in line_content if item]
        genes_from_file.append(line_content)
    
    target_genes_from_files.append(genes_from_file)

print("Target genes from all files:")
print(target_genes_from_files)

common_genes = []
file_count = len(target_genes_from_files)

for i in range(file_count):

    if i == file_count - 1: # The last file, no more comparisons
        break

    print(f"Target genes from the current file [{i}]: {target_genes_from_files[i]}")

    for current_target_genes in target_genes_from_files[i]:

        print(f"Current target genes: {current_target_genes}")
        
        for j in range(i + 1, file_count):
            
            print(f"Target genes from the next file [{j}]: {target_genes_from_files[j]}")

            for current_target_gene in current_target_genes:

                print(f"Current target gene: {current_target_gene}")

                presence_in_file_counter = 1

                for next_target_genes in target_genes_from_files[j]:

                    if current_target_gene in next_target_genes:

                        presence_in_file_counter += 1

                        if current_target_gene not in common_genes:
                            
                            if is_common_for_all:

                                if presence_in_file_counter == file_count:
                                    common_genes.append(current_target_gene)
                                else:
                                    continue
                            else:
                                common_genes.append(current_target_gene)

print("Common target genes across all files:")
print(common_genes)

# Save common genes to a file
if common_genes is None or len(common_genes) == 0:
    print("No common genes found. Exiting without creating an output file.")
    sys.exit(0)
    
file_name = input("Enter the name for the output file (without extension): ")

if file_name == "":
    file_name = "common_genes"

output_file = folder_path / f"{file_name}.txt"

with open(output_file, "w") as f:
    for gene in common_genes:
        f.write(f"{gene}\n")