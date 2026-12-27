import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkinter.scrolledtext import ScrolledText
import nmap
import threading
import socket
import ipaddress

# Get Local IP and subnet
def get_local_subnet():
    try:
        local_ip = socket.gethostbyname(socket.gethostname())
        if local_ip.startswith("127.") or local_ip.startswith("0."):
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            s.close()
        ip_obj = ipaddress.ip_interface(local_ip + '/24')
        return str(ip_obj.network)
    except:
        return ""

# Export result
def export_results():
    content = output_box.get("1.0", tk.END)
    if not content.strip():
        messagebox.showinfo("No Data", "There's no result to export.")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text File", "*.txt"), ("CSV File", "*.csv")],
        title="Save Scan Result"
    )
    if file_path:
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            messagebox.showinfo("Success", f"Scan results saved to:\n{file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file:\n{e}")

# Main scanning function with ping sweep
def run_scan():
    target = ip_entry.get()
    port_range = port_entry.get()

    if not target or not port_range:
        messagebox.showwarning("Input Error", "Please enter both IP address and port range.")
        return

    output_box.delete('1.0', tk.END)
    status_label.config(text="Running Ping Sweep...", fg="blue")
    progress_bar.start(10)

    def scan_thread():
        try:
            scanner = nmap.PortScanner()

            # Ping sweep: discover live hosts
            output_box.insert(tk.END, f"Running ping sweep on {target}...\n")
            scanner.scan(hosts=target, arguments="-sn")
            live_hosts = scanner.all_hosts()

            if not live_hosts:
                output_box.insert(tk.END, "No live hosts detected.\n")
                status_label.config(text="No Hosts Found ❌", fg="red")
                progress_bar.stop()
                return

            output_box.insert(tk.END, f"Found {len(live_hosts)} live host(s): {', '.join(live_hosts)}\n\n")
            status_label.config(text="Scanning live hosts...", fg="blue")

            # Now run port scan on each live host
            for host in live_hosts:
                output_box.insert(tk.END, f"Scanning {host} on ports {port_range}...\n")
                scanner.scan(host, port_range)
                output_box.insert(tk.END, f"Host: {host} ({scanner[host].hostname()})\n")
                output_box.insert(tk.END, f"State: {scanner[host].state()}\n")

                for proto in scanner[host].all_protocols():
                    output_box.insert(tk.END, f"\nProtocol: {proto}\n")
                    port_list = scanner[host][proto].keys()
                    for port in sorted(port_list):
                        state = scanner[host][proto][port]['state']
                        name = scanner[host][proto][port]['name']
                        output_box.insert(tk.END, f"Port: {port}\tState: {state}\tService: {name}\n")
                output_box.insert(tk.END, "\n" + "-"*60 + "\n")

            status_label.config(text="Scan Completed ✅", fg="green")
        except Exception as e:
            output_box.insert(tk.END, f"Error: {e}")
            status_label.config(text="Scan Failed ❌", fg="red")
        finally:
            progress_bar.stop()

    threading.Thread(target=scan_thread).start()

# Clear inputs and output
def clear_all():
    ip_entry.delete(0, tk.END)
    port_entry.delete(0, tk.END)
    output_box.delete('1.0', tk.END)
    status_label.config(text="Ready", fg="green")
    progress_bar.stop()

# === GUI SETUP ===
root = tk.Tk()
root.title("Professional Network Scanner - by Abacha (coder)")
root.geometry("950x650")
root.configure(bg="#f0f4f8")

style = ttk.Style()
style.theme_use("clam")

# Header
header = tk.Label(root, text="🛡️Network Scanner Tool", font=("Segoe UI", 20, "bold"), bg="#f0f4f8", fg="#1f3a93")
Abacha = tk.Label(root, text="By Abacha (Ab-tech)", font=("Segoe UI", 10), bg="#f0f4f8", fg="#020202")

header.pack(pady=15)
Abacha.pack(pady=5)

# Input Frame
input_frame = ttk.Frame(root, padding=10)
input_frame.pack(pady=5)

ttk.Label(input_frame, text="Target IP / Subnet:", font=("Segoe UI", 12)).grid(row=0, column=0, padx=5, pady=5, sticky="w")
ip_entry = ttk.Entry(input_frame, width=35, font=("Segoe UI", 11))
ip_entry.grid(row=0, column=1, padx=10, pady=5)
ip_entry.insert(0, get_local_subnet())

ttk.Label(input_frame, text="Port Range:", font=("Segoe UI", 12)).grid(row=1, column=0, padx=5, pady=5, sticky="w")
port_entry = ttk.Entry(input_frame, width=35, font=("Segoe UI", 11))
port_entry.grid(row=1, column=1, padx=10, pady=5)
port_entry.insert(0, "1-1000")

# Button Frame
button_frame = ttk.Frame(root)
button_frame.pack(pady=10)

scan_button = ttk.Button(button_frame, text="🔍 Start Scan", command=run_scan)
scan_button.grid(row=0, column=0, padx=10)

clear_button = ttk.Button(button_frame, text="🧹 Clear", command=clear_all)
clear_button.grid(row=0, column=1, padx=10)

export_button = ttk.Button(button_frame, text="📤 Export", command=export_results)
export_button.grid(row=0, column=2, padx=10)

# Progress Bar
progress_bar = ttk.Progressbar(root, mode="indeterminate", length=300)
progress_bar.pack(pady=5)

# Output Box
output_box = ScrolledText(root, width=120, height=20, font=("Consolas", 10), bg="#ffffff", fg="#000000")
output_box.pack(pady=10)

# Status Label
status_label = tk.Label(root, text="Ready", font=("Segoe UI", 11), fg="green", bg="#f0f4f8")
status_label.pack(pady=5)

root.mainloop()
