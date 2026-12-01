import unittest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from Pages.ExpenseclaimsPage import Expenseclaims

from configReader import ConfigReader

from Pages.LoginPage import loginPage
import pytest
import pyscreenrec
from pathlib import Path
from datetime import datetime


class Login(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # --- Chrome Options Setup ---
        chrome_options = Options()
        # 1 = Allow, 2 = Block
        prefs = {"profile.default_content_setting_values.notifications": 1}
        chrome_options.add_experimental_option("prefs", prefs)
        chrome_options.add_argument("--start-maximized")

        # Initialize WebDriver with options
        cls.driver = webdriver.Chrome(options=chrome_options)
        cls.driver.implicitly_wait(3)

        # Call login once setup is done
        cls.login()

        # -------------------------------------

    def setUp(self):
            # Start recording after setUpClass login to avoid recording credentials.
            project_dir = Path(__file__).resolve().parent.parent
            recordings_dir = project_dir / "recordings"
            recordings_dir.mkdir(parents=True, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            self.video_path = recordings_dir / f"{self._testMethodName}_{timestamp}.mp4"
            self.recorder = pyscreenrec.ScreenRecorder()
            self.recorder.start_recording(str(self.video_path), 10)
            print(f"Recording started: {self.video_path}")

    def tearDown(self):
            # unittest calls this after a normally completed or failing test method.
            if hasattr(self, "recorder"):
                self.recorder.stop_recording()
                print(f"Recording saved: {self.video_path}")

    # -----------------------------------------------------


    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

    @classmethod
    def login(cls):
        driver = cls.driver
        config = ConfigReader(r"C:\Users\CT_USER\PycharmProjects\BOOKKEEPING\config.properties")

        # Instance of login_page
        loginpage = loginPage(driver)

        # Open the site
        driver.get(config.get_value("DEFAULT", "URL"))

        # Login flow
        loginpage.enter_username(config.get_value("DEFAULT", "USERNAME"))
        time.sleep(1)
        loginpage.enter_password(config.get_value("DEFAULT", "Password"))
        time.sleep(1)
        loginpage.click_sign_in_button()
        time.sleep(5)

        # Menu navigation
        loginpage.Click_On_Menu()
        time.sleep(2)
        loginpage.Click_Bookkeeping()
        time.sleep(2)


        if __name__ == "__main__":
            unittest.main()

    @pytest.mark.navigation("Login >> Admin Dashboard >> Bookkeeping >> Client ")
    @pytest.mark.description(f"Go to Select Admin panel >> click Home >> click bookkeeping >> go for Client >> expense-claims")
    def test_15_Expense_claims(self):
        client_section = Expenseclaims(driver=self.driver)

        # Open company
        client_section.Select_Search()
        time.sleep(.2)
        client_section.Enter_Company()
        time.sleep(.2)
        client_section.Click_Company()
        time.sleep(.2)

        # Open Expense Claims
        # client_section.Click_Input()
        # time.sleep(.2)
        # client_section.Click_Expense_Claims()
        # time.sleep(.2)
        # client_section.Click_Expense_Claims_Button()
        # time.sleep(.2)

        client_section.Click_Input_Expense()
        time.sleep(.2)

        # Fill claim details
        client_section.Select_Directors()
        time.sleep(.2)
        client_section.Enter_Remark()
        time.sleep(.2)
        client_section.Add_Attachment()
        time.sleep(.2)

        # Fill expense details
        client_section.Enter_Bill_No()
        time.sleep(.2)
        client_section.Enter_Description()
        time.sleep(.2)
        client_section.Select_Account()
        time.sleep(.2)
        client_section.Base_Amount()
        time.sleep(.2)
        client_section.Select_Vat()
        time.sleep(.2)

        # Save expense
        client_section.Save_Expense()
        time.sleep(.2)
        client_section.wait_for_loader_to_disappear()

        print("Expense claim created successfully.")












    @classmethod
    def tearDownClass(cls):
        """
        This method runs once after all test methods finish.
        """

        if hasattr(cls, "driver"):
            cls.driver.quit()

        print("Browser closed successfully.")


if __name__ == "__main__":
    unittest.main()
