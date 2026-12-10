import time

# --- Without flush (default False) ---
# Bytes sit in the buffer until it fills OR the program exits.
# In the VS Code terminal (a TTY) this is line-buffered, so it *looks* instant.
# Redirect to a file (python script.py > out.txt) and it hides until exit.
print("\n--- without flush (default False) ---")
for i in range(3):
    time.sleep(5)
    print(f"step {i}")
    time.sleep(5)

# --- With flush=True ---
# Each print is pushed to the destination IMMEDIATELY.
# Watch it live with:  python script.py > out.txt   then   tail -f out.txt
print("\n--- with flush=True ---")
for i in range(3):
    time.sleep(5)
    print(f"step {i}, flush=True")
    time.sleep(5)

# 🧪 Try this at the terminal to *see* the difference:
#   python session1_flush_demo.py > out.txt
#   tail -f out.txt
# First block: silent until the script exits.
# Second block: one line per second, live.