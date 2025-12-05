from playwright.sync_api import Page


class Dashboard:
    def __init__(self, page: Page):
        self.page = page

    def get_title(self):
        self.page.wait_for_selector("//a[@href='/web/index.php/admin/viewAdminModule']", timeout=10000)
        self.page.click("//a[@href='/web/index.php/admin/viewAdminModule']")
        return self.page.title()
