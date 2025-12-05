import os
from playwright.sync_api import sync_playwright
from pages.login import Login
from pages.dashboard import Dashboard
from pages.Leave import Leave
from pages.PIM import PIM
from pages.Admin import Admin


def run_test():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=False)

        # Check if storage_state.json exists
        storage_file = "storage_state.json"
        if os.path.exists(storage_file):
            context = browser.new_context(storage_state=storage_file)
        else:
            context = browser.new_context()
            page = context.new_page()
            page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

            # Perform login only once
            login = Login(page)
            login.login("Admin", "admin123")  # adjust credentials if needed

            # Save storage state for reuse
            context.storage_state(path=storage_file)

        page = context.new_page()
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")

        # Dashboard
        dashboard = Dashboard(page)
        print("Page title:", dashboard.get_title())

        # Admin
        admin = Admin(page)
        admin.navigate_to_admin()
        admin.assert_module("Admin")

        # PIM
        pim = PIM(page)
        pim.navigate_to_pim()
        pim.assert_module("PIM")

        # Leave
        leave = Leave(page)
        leave.navigate_to_leave()
        leave.assert_module("Leave")


if __name__ == "__main__":
    run_test()
