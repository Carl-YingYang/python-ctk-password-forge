import customtkinter as ctk
import random
import string  # Import 'string' to get pre-made lists of letters (a-z, A-Z)

# --- 1. CONFIGURATION & THEME ---
# Setting the visual vibe of the app (Cyberpunk/Hacker Green)
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

# Constants for Colors (Para madaling palitan kung gusto mo mag-redesign later)
COLOR_BG = "#1a1a1a"      # Almost black background
COLOR_FRAME = "#2b2b2b"   # Dark gray container
COLOR_ACCENT = "#2CC985"  # Neon Green (Matrix style)
COLOR_TEXT = "#E0E0E0"    # Off-white text for readability

# --- 2. LOGIC FUNCTIONS (The Brains) ---


def generate_pass():
    """
    Main Logic: Gather settings, pick random chars, and display result.
    """
    try:
        # Step A: Get values from the UI controls
        # .get() always returns the current value of the widget
        length = int(slider_length.get())
        use_upper = check_upper.get()   # Returns 1 (True) or 0 (False)
        use_digits = check_digits.get()
        use_symbols = check_symbols.get()

        # Step B: Create the 'Pool' of characters to choose from
        # We start with lowercase because a password always needs letters
        char_pool = string.ascii_lowercase

        # We add more characters based on user checkboxes
        if use_upper:
            char_pool += string.ascii_uppercase  # Adds ABC...Z
        if use_digits:
            char_pool += string.digits          # Adds 0123...9
        if use_symbols:
            char_pool += string.punctuation     # Adds !@#$...

        # Step C: The Algorithm
        # 1. Loop 'length' times (e.g., 12 times)
        # 2. Pick a random char from char_pool
        # 3. Join them all together into one string
        password = "".join(random.choice(char_pool) for _ in range(length))

        # Step D: Display Output
        entry_result.delete(0, "end")  # Clear the old password first
        entry_result.insert(0, password)  # Insert the new one

    except IndexError:
        # Failsafe: If somehow the char_pool is empty
        entry_result.delete(0, "end")
        entry_result.insert(0, "Error")


def copy_to_clipboard():
    """
    Logic to copy the text to the computer's clipboard.
    """
    # 1. Get the text currently inside the entry box
    password = entry_result.get()

    if password:  # Only copy if password is not empty
        # 2. Clear current clipboard (Standard Practice)
        root.clipboard_clear()

        # 3. Append our password to the system clipboard
        root.clipboard_append(password)

        # 4. Visual Feedback (Para alam ng user na gumana)
        lbl_copied.configure(text="Copied to Clipboard!",
                             text_color=COLOR_ACCENT)

        # 5. Timer: Remove the "Copied!" text after 2000ms (2 seconds)
        root.after(2000, lambda: lbl_copied.configure(text=""))


def update_slider_label(value):
    """
    Real-time update: Changes the number label while sliding.
    """
    lbl_length_val.configure(text=f"{int(value)}")

# --- 3. UI CONSTRUCTION (The Body) ---


root = ctk.CTk()
root.title("Secure Pass Gen")
root.geometry("400x600")  # Width x Height
root.resizable(False, False)  # Lock window size

# === HEADER SECTION ===
lbl_title = ctk.CTkLabel(
    root,
    text="PASSWORD\nGENERATOR",
    font=("Roboto", 24, "bold"),
    text_color="white"
)
lbl_title.pack(pady=(30, 20))  # Add space on top/bottom

# === RESULT SECTION (Display Box) ===
frame_result = ctk.CTkFrame(root, fg_color=COLOR_FRAME, corner_radius=10)
frame_result.pack(pady=10, padx=20, fill="x")

# We use an Entry box so users can manually select text if they want
entry_result = ctk.CTkEntry(
    frame_result,
    font=("Consolas", 22),  # 'Consolas' is monospaced (good for code/passwords)
    height=60,
    border_width=0,
    fg_color="transparent",  # Make it blend with the frame
    justify="center",
    text_color=COLOR_ACCENT
)
entry_result.pack(pady=10, padx=10, fill="x")

# Small label that appears only when you click Copy
lbl_copied = ctk.CTkLabel(frame_result, text="", font=("Arial", 12))
lbl_copied.pack(pady=(0, 10))


# === SETTINGS SECTION (Slider & Checks) ===
frame_settings = ctk.CTkFrame(root, fg_color="transparent")
frame_settings.pack(pady=20, padx=30, fill="x")

# -- Length Slider --
lbl_length_title = ctk.CTkLabel(
    frame_settings, text="Password Length", font=("Arial", 14, "bold"))
lbl_length_title.pack(anchor="w")  # anchor='w' means align West (Left)

frame_slider = ctk.CTkFrame(frame_settings, fg_color="transparent")
frame_slider.pack(fill="x", pady=5)

slider_length = ctk.CTkSlider(
    frame_slider,
    from_=8,
    to=32,
    number_of_steps=24,  # Snaps to integers
    command=update_slider_label,  # Calls function when moved
    progress_color=COLOR_ACCENT
)
slider_length.pack(side="left", fill="x", expand=True)
slider_length.set(12)  # Default start value

# The number label next to slider
lbl_length_val = ctk.CTkLabel(
    frame_slider, text="12", font=("Arial", 18, "bold"), width=40)
lbl_length_val.pack(side="right", padx=10)

# -- Checkboxes --
# We create instances of CheckBox and default them to selected (On)
check_upper = ctk.CTkCheckBox(frame_settings, text="Uppercase (A-Z)",
                              font=("Arial", 14), hover_color=COLOR_ACCENT, fg_color=COLOR_ACCENT)
check_upper.pack(anchor="w", pady=10)
check_upper.select()

check_digits = ctk.CTkCheckBox(frame_settings, text="Digits (0-9)", font=(
    "Arial", 14), hover_color=COLOR_ACCENT, fg_color=COLOR_ACCENT)
check_digits.pack(anchor="w", pady=10)
check_digits.select()

check_symbols = ctk.CTkCheckBox(frame_settings, text="Symbols (@#$)", font=(
    "Arial", 14), hover_color=COLOR_ACCENT, fg_color=COLOR_ACCENT)
check_symbols.pack(anchor="w", pady=10)


# === ACTION BUTTONS ===
# The Main Button
btn_generate = ctk.CTkButton(
    root,
    text="GENERATE PASSWORD",
    font=("Arial", 16, "bold"),
    height=50,
    fg_color=COLOR_ACCENT,
    text_color="black",
    hover_color="#26a870",
    command=generate_pass  # Connects to logic
)
btn_generate.pack(pady=10, padx=30, fill="x")

# The COPY Button
btn_copy = ctk.CTkButton(
    root,
    text="Copy to Clipboard",
    font=("Arial", 14),
    height=40,
    fg_color="#444",  # Dark gray to differentiate from main action
    hover_color="#555",
    command=copy_to_clipboard  # Connects to copy logic
)
btn_copy.pack(pady=5, padx=30, fill="x")

# Run the generator once at start so the box isn't empty
generate_pass()

# Start the App
root.mainloop()

# --- END OF FILE ---
