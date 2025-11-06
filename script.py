# define amount
rows_in_plate = 8
rows_per_grid = 3
columns_per_grid = 5

x_spacing = 100  # mm
y_spacing = 9.0  # mm
plate_spacing = 20

x_start = 0.0
y_start = 0.0

pause_time = 0.1  # seconds
feed_rate = 1000

# This is where we will build our G-code
gcode_commands = []

# --- Setup G-code ---
gcode_commands.append("G21 ; Set units to mm")
gcode_commands.append("G90 ; Set to absolute positioning")
gcode_commands.append("G0 X0 Y0")
gcode_commands.append(f"G4 {pause_time}")

# --- The "For Loops" ---
for column in range(columns_per_grid):
    current_x = x_start + (column * x_spacing)
    for row in range(rows_per_grid):
        for plate_row in range(rows_in_plate):
            current_y = (row * 83) + y_start + plate_row * y_spacing

            # 1. Move to the point (pen up)
            gcode_commands.append(
                f"\n; --- Moving to point ({current_x}, {current_y}) ---"
            )
            gcode_commands.append(f"G0 X{current_x} Y{current_y}")
            print(f"G0 X{current_x} Y{current_y}")

            # 3. Pause
            gcode_commands.append(f"G4 P{pause_time}")


# --- Finish G-code ---
gcode_commands.append("\n; --- Job Done, return to home ---")
gcode_commands.append("G0 X0 Y0")

# --- Write to file ---
file_name = "acrodrawer.nc"
with open(file_name, "w") as f:
    for line in gcode_commands:
        f.write(line + "\n")

print(f"Success! Your file '{file_name}' is ready.")
