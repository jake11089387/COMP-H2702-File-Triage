
import os
import csv
import hashlib
from datetime import datetime


def load_reference_hashes(filename):
    references = {}

    try:
        with open(filename, "r") as csvfile:
            reader = csv.DictReader(csvfile)

            if reader.fieldnames is None or "sha256" not in reader.fieldnames or "label" not in reader.fieldnames:
                print("Error: Invalid reference CSV format.")
                return references

            for row in reader:
                file_hash = row["sha256"].strip().lower()
                label = row["label"].strip()

                if len(file_hash) == 64 and all(c in "0123456789abcdef" for c in file_hash) and label != "":
                    references[file_hash] = label
                else:
                    print("Warning: Invalid reference entry skipped.")

    except FileNotFoundError:
        print("Error: Reference CSV file not found.")

    except Exception as error:
        print("Error reading reference file:", error)

    return references


def calculate_hash(filepath):
    hash_object = hashlib.new("sha256")

    with open(filepath, "rb") as file:
        file_data = file.read()

    hash_object.update(file_data)

    return hash_object.hexdigest()


def analyse_files(folder, references):
    results = []

    for filename in os.listdir(folder):

        filepath = os.path.join(folder, filename)

        if os.path.isfile(filepath) and filename.startswith("sample_") and filename.endswith((".txt", ".bin")):

            try:
                file_size = os.path.getsize(filepath)

                if file_size == 0:
                    size_category = "EMPTY"
                elif file_size < 1024:
                    size_category = "SMALL"
                else:
                    size_category = "LARGE"

                modified = os.path.getmtime(filepath)
                modified_time = datetime.fromtimestamp(modified)

                file_hash = calculate_hash(filepath)

                if file_hash in references:
                    status = "KNOWN / REFERENCE MATCH"
                else:
                    status = "UNKNOWN"

                results.append({
                    "filename": filename,
                    "extension": os.path.splitext(filename)[1],
                    "size": file_size,
                    "size_category": size_category,
                    "modified": modified_time,
                    "sha256": file_hash,
                    "status": status
                })

            except Exception as error:
                print("Could not analyse", filename, error)

    return results


def find_duplicates(results):
    hash_groups = {}

    for result in results:
        file_hash = result["sha256"]

        if file_hash not in hash_groups:
            hash_groups[file_hash] = []

        hash_groups[file_hash].append(result["filename"])

    return hash_groups


def save_report(results, filename, hash_groups):
    try:
        with open(filename, "w") as report:

            report.write("FILE TRIAGE AND HASH ANALYSIS REPORT\n")
            report.write("=" * 45 + "\n\n")

            for result in results:
                report.write("Filename: " + result["filename"] + "\n")
                report.write("Extension: " + result["extension"] + "\n")
                report.write("Size: " + str(result["size"]) + " bytes\n")
                report.write("Size Category: " + result["size_category"] + "\n")
                report.write("Last Modified: " + str(result["modified"]) + "\n")
                report.write("SHA-256: " + result["sha256"] + "\n")
                report.write("Status: " + result["status"] + "\n")

                if len(hash_groups[result["sha256"]]) > 1:
                    report.write("Duplicates: " + ", ".join(hash_groups[result["sha256"]]) + "\n")
                else:
                    report.write("Duplicates: No duplicates\n")

                report.write("-" * 45 + "\n")

            known = 0
            unknown = 0
            duplicate_count = 0

            for result in results:
                if result["status"] == "UNKNOWN":
                    unknown += 1
                else:
                    known += 1

            report.write("\nSUMMARY\n")
            report.write("=" * 45 + "\n")
            report.write("Total files analysed: " + str(len(results)) + "\n")
            report.write("Known files: " + str(known) + "\n")
            report.write("Unknown files: " + str(unknown) + "\n")

            report.write("\nDUPLICATE FILE SUMMARY\n")
            report.write("=" * 45 + "\n")

            for file_hash in hash_groups:
                if len(hash_groups[file_hash]) > 1:
                    duplicate_count += 1
                    report.write("SHA-256: " + file_hash + "\n")
                    report.write("Files: " + ", ".join(hash_groups[file_hash]) + "\n")

            report.write("Duplicate groups found: " + str(duplicate_count) + "\n")

        print("\nReport saved successfully:", filename)

    except Exception as error:
        print("Error saving report:", error)


def main():

    default_folder = os.path.dirname(os.path.abspath(__file__))

    print("\nFILE TRIAGE AND HASH ANALYSIS")
    print("=" * 45)

    folder = input("Enter folder path (press Enter for current folder): ").strip()

    if folder == "":
        folder = default_folder

    if not os.path.isdir(folder):
        print("Error: Folder does not exist.")
        return

    reference_file = os.path.join(default_folder, "hashes_reference.csv")

    references = load_reference_hashes(reference_file)

    results = analyse_files(folder, references)

    hash_groups = find_duplicates(results)

    print("\nANALYSIS RESULTS")
    print("=" * 45)

    for result in results:
        print("\nFilename:", result["filename"])
        print("Size:", result["size"], "bytes")
        print("Size Category:", result["size_category"])
        print("SHA-256:", result["sha256"])
        print("Status:", result["status"])

        if len(hash_groups[result["sha256"]]) > 1:
            print("Duplicates:", ", ".join(hash_groups[result["sha256"]]))
        else:
            print("Duplicates: None")

    save_report(
        results,
        os.path.join(folder, "triage_report.txt"),
        hash_groups
    )


if __name__ == "__main__":
    main()
