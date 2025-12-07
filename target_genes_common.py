import sys
from pathlib import Path

folder_path = Path(sys.argv[1])
file_format = sys.argv[2]

files_content = []

for file in folder_path.glob(f"*{file_format}"):
    files_content.append(file.read_text())

target_genes_from_files = [] * len(files_content)

for file_content in files_content:

    lines = file_content.strip().split("\n")

    genes_from_file = []
    
    for line in lines[1:]:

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

                for next_target_genes in target_genes_from_files[j]:

                    if current_target_gene in next_target_genes:
                    
                        if current_target_gene not in common_genes:
                            common_genes.append(current_target_gene)

print("Common target genes across all files:")
print(common_genes)

# Save common genes to a file
output_file = folder_path / "common_target_genes.txt"

with open(output_file, "w") as f:
    for gene in common_genes:
        f.write(f"{gene}\n")