from playwright.sync_api import Page, expect


class Leave:
    def __init__(self, page: Page):
        self.page = page
        self.header = page.locator("h6.oxd-topbar-header-breadcrumb-module")

    def navigate_to_leave(self):
        self.page.locator("//a[@href='/web/index.php/leave/viewLeaveModule']").click()

    def assert_module(self, expected_text: str):
        expect(self.header).to_have_text(expected_text)
