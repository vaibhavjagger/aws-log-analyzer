def analyze():
    errors = 0
    warnings = 0

    with open("sample.log") as f:
        for line in f:
            if "ERROR" in line:
                errors += 1
            elif "WARNING" in line:
                warnings += 1

    print("Errors:", errors)
    print("Warnings:", warnings)

if __name__ == "__main__":
    analyze()
