import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

COLORS = {
    "bg": "#F0F4FA",
    "card": "#FFFFFF",
    "sidebar": "#1B2A4A",
    "accent_light": "#2E4070",
    "btn": "#1B2A4A",
    "btn_hover": "#2E4070",
    "icon_bg": "#E8EEF8",
    "divider": "#D0DAF0",
    "text_dark": "#1B2A4A",
    "text_mid": "#3A4F78",
    "text_light": "#7A8FAD",
    "text_white": "#FFFFFF",
    "footer": "#E4EAF6",
    "exit": "#C8D5EE",
    "exit_hover": "#A0B4D8",
    "green": "#2ECC71",
    "red": "#E74C3C",
    "gold": "#F39C12",
}


def start_ui(
        place_order, track_order, request_return, view_status,
        approve_order, reject_order, check_inventory, view_reports,
        manage_users, manage_suppliers, monitor_fraud, generate_reports,
        process_refund, receive_stock, dispatch_order, add_stock, check_stock_wh):

    app = ctk.CTk()
    app.title("Inventory & Supply Chain Automation System")
    app.geometry("780x700")
    app.configure(fg_color=COLORS["bg"])
    app.resizable(False, False)

    # ── helpers ────────────────────────────────────────────────────────────────

    def styled_toplevel(title_text, width=560, height=500):
        win = ctk.CTkToplevel(app)
        win.title(title_text)
        win.geometry(f"{width}x{height}")
        win.configure(fg_color=COLORS["bg"])
        win.resizable(False, False)
        win.grab_set()
        return win

    def add_header(win, title, subtitle, icon, accent="#1B2A4A"):
        header = ctk.CTkFrame(win, fg_color=accent, corner_radius=0, height=90)
        header.pack(fill="x")
        header.pack_propagate(False)

        inner = ctk.CTkFrame(header, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=24, pady=14)

        icon_badge = ctk.CTkFrame(inner, fg_color="#E8EEF8", width=48, height=48, corner_radius=12)
        icon_badge.pack(side="left", padx=(0, 14))
        icon_badge.pack_propagate(False)
        ctk.CTkLabel(icon_badge, text=icon, font=("Arial", 22), text_color=COLORS["text_white"]).place(relx=0.5, rely=0.5, anchor="center")

        text_col = ctk.CTkFrame(inner, fg_color="transparent")
        text_col.pack(side="left", fill="y")
        ctk.CTkLabel(text_col, text=title, font=("Georgia", 17, "bold"),
                     text_color=COLORS["text_white"], anchor="w").pack(anchor="w")
        ctk.CTkLabel(text_col, text=subtitle, font=("Helvetica", 10),
                     text_color="#A0B4D8", anchor="w").pack(anchor="w")

    def action_btn(parent, text, icon, command, color=None):
        color = color or COLORS["btn"]
        row = ctk.CTkFrame(parent, fg_color=COLORS["card"], corner_radius=10, height=52)
        row.pack(fill="x", padx=28, pady=5)
        row.pack_propagate(False)

        badge = ctk.CTkFrame(row, fg_color=COLORS["icon_bg"], width=38, height=38, corner_radius=8)
        badge.place(relx=0, rely=0.5, anchor="w", x=12)
        badge.pack_propagate(False)
        ctk.CTkLabel(badge, text=icon, font=("Arial", 16)).place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(row, text=text, font=("Helvetica", 12, "bold"),
                     text_color=COLORS["text_dark"], anchor="w").place(relx=0, rely=0.5, anchor="w", x=62)

        btn = ctk.CTkButton(row, text="→", width=38, height=30,
                            fg_color=color, hover_color=COLORS["btn_hover"],
                            font=("Arial", 14, "bold"), corner_radius=8,
                            command=command)
        btn.place(relx=1, rely=0.5, anchor="e", x=-12)

        row.bind("<Enter>", lambda e: row.configure(fg_color=COLORS["icon_bg"]))
        row.bind("<Leave>", lambda e: row.configure(fg_color=COLORS["card"]))

    def divider(parent, label=""):
        f = ctk.CTkFrame(parent, fg_color="transparent")
        f.pack(fill="x", padx=28, pady=(10, 2))
        if label:
            ctk.CTkLabel(f, text=label, font=("Helvetica", 9, "bold"),
                         text_color=COLORS["text_light"]).pack(anchor="w")
        ctk.CTkFrame(f, fg_color=COLORS["divider"], height=1).pack(fill="x", pady=(2, 0))
            # ── input popups ─────────────────────────────────────────

    def popup_add_stock():
        win = styled_toplevel("Add Stock", 350, 360)

        id_e = ctk.CTkEntry(win, placeholder_text="Product ID")
        id_e.pack(pady=6)

        name_e = ctk.CTkEntry(win, placeholder_text="Product Name")
        name_e.pack(pady=6)

        price_e = ctk.CTkEntry(win, placeholder_text="Price")
        price_e.pack(pady=6)

        qty_e = ctk.CTkEntry(win, placeholder_text="Quantity")
        qty_e.pack(pady=6)

        def submit():
            try:
                pid = int(id_e.get())
                name = name_e.get()
                price = int(price_e.get())
                qty = int(qty_e.get())

                add_stock(pid, name, price, qty)

                messagebox.showinfo("Success", f"{qty} units of {name} added successfully!")

                win.destroy()

            except:
                messagebox.showerror("Error", "Please enter valid values")

        ctk.CTkButton(win, text="Add Stock", command=submit).pack(pady=12)


    def popup_receive_stock():
        win = styled_toplevel("Receive Stock", 350, 360)

        id_e = ctk.CTkEntry(win, placeholder_text="Product ID")
        id_e.pack(pady=6)

        name_e = ctk.CTkEntry(win, placeholder_text="Product Name")
        name_e.pack(pady=6)

        price_e = ctk.CTkEntry(win, placeholder_text="Price")
        price_e.pack(pady=6)

        qty_e = ctk.CTkEntry(win, placeholder_text="Quantity")
        qty_e.pack(pady=6)

        def submit():
            try:
                pid = int(id_e.get())
                name = name_e.get()
                price = int(price_e.get())
                qty = int(qty_e.get())

                receive_stock(pid, name, price, qty)

                messagebox.showinfo("Success", "Stock received successfully!")
                win.destroy()

            except:
                messagebox.showerror("Error", "Please enter valid values")

        ctk.CTkButton(win, text="Receive Stock", command=submit).pack(pady=12)


    def popup_dispatch():
        win = styled_toplevel("Dispatch Order", 300, 260)

        pid = ctk.CTkEntry(win, placeholder_text="Product ID")
        pid.pack(pady=6)

        qty = ctk.CTkEntry(win, placeholder_text="Quantity")
        qty.pack(pady=6)

        def submit():
            try:
                dispatch_order(int(pid.get()), int(qty.get()))

                messagebox.showinfo("Success", "Order dispatched successfully!")
                win.destroy()

            except:
                messagebox.showerror("Error", "Invalid dispatch data")

        ctk.CTkButton(win, text="Dispatch", command=submit).pack(pady=10)


    def popup_place_order():
        win = styled_toplevel("Place Order", 300, 220)

        oid = ctk.CTkEntry(win, placeholder_text="Order ID")
        oid.pack(pady=10)

        def submit():
            try:
                place_order(oid.get())
                messagebox.showinfo("Success", "Order placed successfully!")
                win.destroy()
            except:
                messagebox.showerror("Error", "Invalid Order ID")

        ctk.CTkButton(win, text="Place Order", command=submit).pack(pady=10)


    def popup_return():
        win = styled_toplevel("Return Request", 320, 260)

        oid = ctk.CTkEntry(win, placeholder_text="Order ID")
        oid.pack(pady=6)

        reason = ctk.CTkEntry(win, placeholder_text="Reason")
        reason.pack(pady=6)

        def submit():
            try:
                request_return(oid.get(), reason.get())
                messagebox.showinfo("Success", "Return request submitted")
                win.destroy()
            except:
                messagebox.showerror("Error", "Invalid return request")

        ctk.CTkButton(win, text="Submit Return", command=submit).pack(pady=10)
    def popup_track_order():
        win = styled_toplevel("Track Order", 300, 200)

        oid = ctk.CTkEntry(win, placeholder_text="Order ID")
        oid.pack(pady=10)

        def submit():
            try:
                track_order(oid.get())
                messagebox.showinfo("Success", "Order status displayed in system")
                win.destroy()
            except:
                messagebox.showerror("Error", "Order not found")

        ctk.CTkButton(win, text="Track", command=submit).pack(pady=10)
    

    def popup_check_inventory():
        win = styled_toplevel("Check Inventory", 300, 220)

        pid = ctk.CTkEntry(win, placeholder_text="Product ID")
        pid.pack(pady=10)

        def submit():
            try:
                check_inventory(int(pid.get()))

                messagebox.showinfo("Success", "Inventory checked successfully")
                win.destroy()

            except:
                messagebox.showerror("Error", "Product not found")

        ctk.CTkButton(win, text="Check", command=submit).pack(pady=10)
    def popup_view_status():
        win = styled_toplevel("View Status", 300, 200)

        oid = ctk.CTkEntry(win, placeholder_text="Order ID")
        oid.pack(pady=10)

        def submit():
            try:
                view_status(oid.get())

                messagebox.showinfo("Success", "Order status retrieved")
                win.destroy()

            except:
                messagebox.showerror("Error", "Order not found")

        ctk.CTkButton(win, text="Check", command=submit).pack(pady=10)
    def popup_approve_order():
        win = styled_toplevel("Approve Order", 300, 200)

        oid = ctk.CTkEntry(win, placeholder_text="Order ID")
        oid.pack(pady=10)

        def submit():
            try:
                approve_order(oid.get())

                messagebox.showinfo("Success", "Order approved successfully")
                win.destroy()

            except:
                messagebox.showerror("Error", "Order not found")

        ctk.CTkButton(win, text="Approve", command=submit).pack(pady=10)
    def popup_check_stock_wh():
        win = styled_toplevel("Check Stock", 300, 220)

        pid = ctk.CTkEntry(win, placeholder_text="Product ID")
        pid.pack(pady=10)

        def submit():
            try:
                check_stock_wh(int(pid.get()))
                messagebox.showinfo("Success", "Stock checked successfully")
                win.destroy()
            except:
                messagebox.showerror("Error", "Product not found")

        ctk.CTkButton(win, text="Check", command=submit).pack(pady=10)
    def popup_reject_order():
        win = styled_toplevel("Reject Order", 300, 200)

        oid = ctk.CTkEntry(win, placeholder_text="Order ID")
        oid.pack(pady=10)

        def submit():
            try:
                reject_order(oid.get())

                messagebox.showinfo("Success", "Order rejected successfully")
                win.destroy()

            except:
                messagebox.showerror("Error", "Order not found")

        ctk.CTkButton(win, text="Reject", command=submit).pack(pady=10)
    def popup_monitor_fraud():
        win = styled_toplevel("Monitor Fraud", 300, 200)

        amount = ctk.CTkEntry(win, placeholder_text="Order Amount")
        amount.pack(pady=10)

        def submit():
            try:
                monitor_fraud(int(amount.get()))

                messagebox.showinfo("Success", "Fraud check completed")
                win.destroy()

            except:
                messagebox.showerror("Error", "Invalid amount")

        ctk.CTkButton(win, text="Check", command=submit).pack(pady=10)
    def popup_refund():
        win = styled_toplevel("Refund Payment", 300, 250)

        pid = ctk.CTkEntry(win, placeholder_text="Payment ID")
        pid.pack(pady=6)

        amount = ctk.CTkEntry(win, placeholder_text="Amount")
        amount.pack(pady=6)

        def submit():
            try:
                process_refund(pid.get(), int(amount.get()))

                messagebox.showinfo("Success", "Refund processed successfully")
                win.destroy()

            except:
                messagebox.showerror("Error", "Refund failed")

        ctk.CTkButton(win, text="Refund", command=submit).pack(pady=10)
    def popup_view_reports():

        win = styled_toplevel("View Reports", 320, 260)

        rid = ctk.CTkEntry(win, placeholder_text="Report ID")
        rid.pack(pady=6)

        rtype = ctk.CTkEntry(win, placeholder_text="Report Type")
        rtype.pack(pady=6)

        date = ctk.CTkEntry(win, placeholder_text="Date")
        date.pack(pady=6)

        def submit():
            try:
                view_reports(rid.get(), rtype.get(), date.get())

                messagebox.showinfo("Success", "Report generated successfully")
                win.destroy()

            except:
                messagebox.showerror("Error", "Report generation failed")

        ctk.CTkButton(win, text="Generate Report", command=submit).pack(pady=10)
    # ── dashboards ─────────────────────────────────────────────────────────────

    def user_dashboard():
        win = styled_toplevel("User Dashboard")
        add_header(win, "User Portal", "Manage your orders & returns", "🛍")
        divider(win, "ORDER MANAGEMENT")
        action_btn(win, "Place Order", "🛒", popup_place_order)
        action_btn(win, "Track Order", "📦", popup_track_order)
        divider(win, "RETURNS & STATUS")
        action_btn(win, "Request Return", "↩", popup_return)
        action_btn(win, "View Status", "👁", popup_view_status)

    def manager_dashboard():
        win = styled_toplevel("Manager Dashboard")
        add_header(win, "Manager Console", "Approve orders & monitor reports", "📋")
        divider(win, "ORDER CONTROL")
        action_btn(win, "Approve Order", "✅", popup_approve_order)
        action_btn(win, "Reject Order", "❌", popup_reject_order)
        divider(win, "INSIGHTS")
        action_btn(win, "Check Inventory", "📊", popup_check_inventory)
        action_btn(win, "View Reports", "📈", popup_view_reports)

    def admin_dashboard():
        win = styled_toplevel("Admin Dashboard", height=560)
        add_header(win, "Admin Control Panel", "System-wide management & security", "⚙")
        divider(win, "PEOPLE & SUPPLIERS")
        action_btn(win, "Manage Users", "👤", manage_users)
        action_btn(win, "Manage Suppliers", "🏭", manage_suppliers)
        divider(win, "FINANCE & COMPLIANCE")
        action_btn(win, "Monitor Fraud", "🔍", popup_monitor_fraud)
        action_btn(win, "Generate Reports", "📝", popup_view_reports)
        action_btn(win, "Process Refund", "💳", popup_refund)

    def warehouse_dashboard():
        win = styled_toplevel("Warehouse Dashboard")
        add_header(win, "Warehouse Hub", "Stock receiving & dispatch operations", "🏪")
        divider(win, "INBOUND")
        action_btn(win, "Receive Stock", "📥", popup_receive_stock)
        action_btn(win, "Add Stock", "➕", popup_add_stock)
        divider(win, "OUTBOUND")
        action_btn(win, "Dispatch Order", "📤", popup_dispatch)
        action_btn(win, "Check Stock", "📦",popup_check_stock_wh)

    # ── login ──────────────────────────────────────────────────────────────────

    def login(role, dashboard):
        win = styled_toplevel(f"{role} Login", width=420, height=380)
        win.configure(fg_color=COLORS["card"])

        ctk.CTkFrame(win, fg_color=COLORS["sidebar"], height=6, corner_radius=0).pack(fill="x")

        body = ctk.CTkFrame(win, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=40, pady=30)

        ctk.CTkLabel(body, text="🔐", font=("Arial", 36)).pack()
        ctk.CTkLabel(body, text=f"{role} Login",
                     font=("Georgia", 18, "bold"),
                     text_color=COLORS["text_dark"]).pack(pady=(6, 2))
        ctk.CTkLabel(body, text="Enter your credentials to continue",
                     font=("Helvetica", 10), text_color=COLORS["text_light"]).pack(pady=(0, 18))

        username = ctk.CTkEntry(body, placeholder_text="Username",
                                height=40, corner_radius=8,
                                border_color=COLORS["divider"], border_width=1)
        username.pack(fill="x", pady=5)

        password = ctk.CTkEntry(body, placeholder_text="Password", show="*",
                                height=40, corner_radius=8,
                                border_color=COLORS["divider"], border_width=1)
        password.pack(fill="x", pady=5)

        def check():
            if username.get() == "admin" and password.get() == "1234":
                win.destroy()
                dashboard()
            else:
                password.delete(0, "end")
                password.configure(border_color=COLORS["red"])
                messagebox.showerror("Login Failed", "Invalid credentials")

        ctk.CTkButton(body, text="Login →", height=42, corner_radius=8,
                      fg_color=COLORS["btn"], hover_color=COLORS["btn_hover"],
                      font=("Helvetica", 13, "bold"), command=check).pack(fill="x", pady=(16, 0))

    # ── main window ────────────────────────────────────────────────────────────

    # Sidebar strip
    side = ctk.CTkFrame(app, fg_color=COLORS["sidebar"], width=220)
    side.pack(side="left", fill="y")
    side.pack_propagate(False)

    ctk.CTkLabel(side, text="⬡", font=("Arial", 32), text_color="#A0B4D8").pack(pady=(30, 4))
    ctk.CTkLabel(side, text="ISCA", font=("Georgia", 16, "bold"),
                 text_color=COLORS["text_white"]).pack()
    ctk.CTkLabel(side, text="Supply Chain System", font=("Helvetica", 9),
                 text_color="#7A8FAD").pack(pady=(0, 30))

    ctk.CTkFrame(side, fg_color="#D0DAF0", height=1).pack(fill="x", padx=20, pady=(0, 20))

    role_meta = [
        ("User", "🛍", "Place & track orders", user_dashboard),
        ("Manager", "📋", "Approve & view reports", manager_dashboard),
        ("Admin", "⚙", "System administration", admin_dashboard),
        ("Warehouse", "🏪", "Stock & dispatch ops", warehouse_dashboard),
    ]

    for r, icon, desc, dash in role_meta:
        btn_frame = ctk.CTkFrame(side, fg_color="transparent")
        btn_frame.pack(fill="x", padx=14, pady=4)
        ctk.CTkButton(btn_frame, text=f"{icon}  {r}",
                      font=("Helvetica", 12, "bold"),
                      fg_color="transparent", hover_color=COLORS["accent_light"],
                      text_color=COLORS["text_white"], anchor="w", height=38,
                      command=lambda d=dash, role=r: login(role, d)).pack(fill="x")
        ctk.CTkLabel(btn_frame, text=f"    {desc}", font=("Helvetica", 9),
                     text_color="#7A8FAD", anchor="w").pack(fill="x")

    ctk.CTkFrame(side, fg_color="#D0DAF0", height=1).pack(fill="x", padx=20, pady=20)
    ctk.CTkButton(side, text="✕  Exit", fg_color=COLORS["exit"],
                  hover_color=COLORS["exit_hover"], text_color=COLORS["text_dark"],
                  font=("Helvetica", 11), height=36,
                  command=app.destroy).pack(padx=20, pady=(0, 20), fill="x")

    # Main content area
    main = ctk.CTkFrame(app, fg_color=COLORS["bg"])
    main.pack(side="left", fill="both", expand=True)

    # Top bar
    topbar = ctk.CTkFrame(main, fg_color=COLORS["card"], height=60, corner_radius=0)
    topbar.pack(fill="x")
    topbar.pack_propagate(False)
    ctk.CTkLabel(topbar, text="Inventory & Supply Chain Automation",
                 font=("Georgia", 14, "bold"), text_color=COLORS["text_dark"]).pack(side="left", padx=24, pady=18)
    ctk.CTkLabel(topbar, text="", font=("Helvetica", 10),
                 text_color=COLORS["green"]).pack(side="right", padx=24)

    # Welcome card
    content = ctk.CTkFrame(main, fg_color="transparent")
    content.pack(fill="both", expand=True, padx=28, pady=24)

    welcome = ctk.CTkFrame(content, fg_color=COLORS["sidebar"], corner_radius=14, height=120)
    welcome.pack(fill="x")
    welcome.pack_propagate(False)
    ctk.CTkLabel(welcome, text="Welcome",
                 font=("Georgia", 18, "bold"), text_color=COLORS["text_white"]).place(x=24, y=22)
    ctk.CTkLabel(welcome, text="Select a portal from the sidebar to get started.",
                 font=("Helvetica", 11), text_color="#A0B4D8").place(x=24, y=56)
    ctk.CTkLabel(welcome, text="⬡", font=("Arial", 60),
             text_color="#A0B4D8").place(relx=1, rely=0.5, anchor="e", x=-20)

    # Role cards grid
    ctk.CTkLabel(content, text="PORTALS", font=("Helvetica", 9, "bold"),
                 text_color=COLORS["text_light"]).pack(anchor="w", pady=(20, 8))

    grid = ctk.CTkFrame(content, fg_color="transparent")
    grid.pack(fill="both", expand=True)
    grid.columnconfigure((0, 1), weight=1)

    card_data = [
        ("🛍", "User Portal", "Orders, tracking & returns", user_dashboard, "User"),
        ("📋", "Manager Console", "Approvals & reporting", manager_dashboard, "Manager"),
        ("⚙", "Admin Panel", "Users, suppliers & fraud", admin_dashboard, "Admin"),
        ("🏪", "Warehouse Hub", "Stock & dispatch ops", warehouse_dashboard, "Warehouse"),
    ]

    for i, (icon, title, desc, dash, role) in enumerate(card_data):
        card = ctk.CTkFrame(grid, fg_color=COLORS["card"], corner_radius=12, height=110)
        card.grid(row=i // 2, column=i % 2, padx=6, pady=6, sticky="nsew")
        card.pack_propagate(False)

        badge = ctk.CTkFrame(card, fg_color=COLORS["icon_bg"], width=44, height=44, corner_radius=10)
        badge.place(x=14, y=16)
        badge.pack_propagate(False)
        ctk.CTkLabel(badge, text=icon, font=("Arial", 20)).place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(card, text=title, font=("Helvetica", 12, "bold"),
                     text_color=COLORS["text_dark"]).place(x=68, y=18)
        ctk.CTkLabel(card, text=desc, font=("Helvetica", 9),
                     text_color=COLORS["text_light"]).place(x=68, y=40)

        ctk.CTkButton(card, text="Open →", height=28, width=80,
                      fg_color=COLORS["btn"], hover_color=COLORS["btn_hover"],
                      font=("Helvetica", 10, "bold"), corner_radius=7,
                      command=lambda d=dash, r=role: login(r, d)).place(x=14, y=66)

        card.bind("<Enter>", lambda e, c=card: c.configure(fg_color=COLORS["icon_bg"]))
        card.bind("<Leave>", lambda e, c=card: c.configure(fg_color=COLORS["card"]))

    # Footer
    footer = ctk.CTkFrame(main, fg_color=COLORS["footer"], height=34, corner_radius=0)
    footer.pack(fill="x", side="bottom")
    footer.pack_propagate(False)
    ctk.CTkLabel(footer, text="",
                 font=("Helvetica", 9), text_color=COLORS["text_light"]).pack(pady=8)

    app.mainloop()