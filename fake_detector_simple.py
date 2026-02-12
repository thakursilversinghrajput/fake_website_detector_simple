import tkinter as tk
from tkinter import messagebox
import requests

# Suspicious keywords often in phishing sites
SUSPICIOUS_KEYWORDS = [
    "login", "verify", "password", "bank", "account", "credit card", "paypal", "ssn"
]

def analyze(url: str) -> dict:
    """
    Returns a dictionary with message and status ('safe' or 'fake')
    """
    url = url.strip()
    if not url.startswith(("http://", "https://")):
        url = "http://" + url
    
    result = []
    status = "safe"

    # Try to fetch the page
    try:
        resp = requests.get(url, timeout=5)
        if resp.status_code == 200:
            result.append("Website is reachable")
        else:
            result.append(f"Website returned status code {resp.status_code}")
    except:
        return {"message": "Website is not reachable or invalid URL", "status": "fake"}

    # Check for suspicious keywords
    text = resp.text.lower()
    found = [k for k in SUSPICIOUS_KEYWORDS if k in text]
    if found:
        result.append(f"Suspicious keywords found: {', '.join(found)}")
        result.append("\nVerdict: Potential Fake / Phishing Website")
        status = "fake"
    else:
        result.append("No suspicious keywords found")
        result.append("\nVerdict: Likely Safe Website")
        status = "safe"

    return {"message": "\n".join(result), "status": status}


# GUI
def run_gui():
    def on_check():
        url = entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a URL")
            return
        output.configure(state="normal")
        output.delete(1.0, tk.END)
        result = analyze(url)
        output.insert(tk.END, result["message"])
        # Set color
        if result["status"] == "safe":
            output.configure(fg="green")
        else:
            output.configure(fg="red")
        output.configure(state="disabled")

    root = tk.Tk()
    root.title("Fake Website Detector")
    root.geometry("600x400")

    tk.Label(root, text="Enter Website URL:", font=("Arial", 12)).pack(pady=10)
    entry = tk.Entry(root, width=50, font=("Arial", 12))
    entry.pack(pady=5)

    tk.Button(root, text="Check Website", command=on_check, font=("Arial", 12)).pack(pady=10)

    output = tk.Text(root, wrap="word", height=15, font=("Consolas", 11))
    output.pack(padx=10, pady=10, fill="both", expand=True)
    output.configure(state="disabled")

    root.mainloop()


if __name__ == "__main__":
    run_gui()
