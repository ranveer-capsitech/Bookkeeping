import unittest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import pyscreenrec
from pathlib import Path
from datetime import datetime

from Pages.Add_Suppliers import Add_Supplier

from configReader import ConfigReader

from Pages.LoginPage import loginPage
import pytest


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
        time.sleep(0.5)
        loginpage.Click_Bookkeeping()
        time.sleep(0.5)


        if __name__ == "__main__":
            unittest.main()

    @pytest.mark.navigation("Login >> Admin Dashboard >> Bookkeeping >> Supplier ")
    @pytest.mark.description(f"Go to Select Admin panel >> click Home >> click bookkeeping >> go for supplier >> click on sell>> click on add supplier section")


    def test_04_Go_Supplier(self):
        client_section = Add_Supplier(driver=self.driver)

        # Open company
        client_section.Select_Search()
        client_section.Enter_Company()
        client_section.Click_Company()

        # Open supplier section
        client_section.Click_Input()

        client_section.Click_Purchase()
        client_section.Select_Suppliers_Section()
        client_section.Click_On_Add_Suppliers()

        # Supplier details
        client_section.Enter_Suppliers_Name()

        # Billing address
        client_section.Click_Billing_Field()
        client_section.Enter_Building()
        client_section.Enter_Street()
        client_section.Enter_City()
        client_section.Enter_County()
        client_section.Select_Country()
        client_section.Enter_Postcode()

        # Contact details
        client_section.Click_Contact_Person()
        client_section.First_Name()
        client_section.Enter_Name()
        client_section.Enter_Contact_Number()
        client_section.Enter_Mail()

        # Account and tax details
        client_section.Account_name()
        client_section.Select_Vat()
        client_section.Enter_Vat()
        client_section.Enter_EORI()
        client_section.Sort_Code()
        client_section.Account_Number()
        client_section.Project_tags()

        # Attachment and save
        client_section.Add_Attachment()
        client_section.Save_Suppliers()
        client_section.wait_for_loader_to_disappear()

        print("Supplier created successfully.")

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