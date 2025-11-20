data_map = {}

with open("T", "r") as f:
    for line in f:
        line = line.strip()

        # skip empty lines
        if not line:
            continue

        # skip comments like "# something"
        if line.startswith("#"):
            continue

        parts = line.split()

        # make sure the line has at least 2 numeric values
        if len(parts) < 2:
            continue

        try:
            key = float(parts[0])
            value = float(parts[1])
            data_map[key] = value
        except ValueError:
            # skip any non-numeric lines
            continue

# your input array
input_array = [0, 10, 20, 30, 40, 50, 60, 70]

output_values = [data_map.get(x, None) for x in input_array]

print("Mapped values:", output_values)

