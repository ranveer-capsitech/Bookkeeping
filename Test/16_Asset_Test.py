import unittest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from Pages.Assets_Page import Asset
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

        cls.driver = webdriver.Chrome(options=chrome_options)
        cls.driver.implicitly_wait(3)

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


        loginpage = loginPage(driver)


        driver.get(config.get_value("DEFAULT", "URL"))


        loginpage.enter_username(config.get_value("DEFAULT", "USERNAME"))
        time.sleep(1)
        loginpage.enter_password(config.get_value("DEFAULT", "Password"))
        time.sleep(1)
        loginpage.click_sign_in_button()
        time.sleep(5)


        loginpage.Click_On_Menu()
        time.sleep(2)
        loginpage.Click_Bookkeeping()
        time.sleep(2)


        if __name__ == "__main__":
            unittest.main()

    @pytest.mark.navigation("Login >> Admin Dashboard >> Bookkeeping >> Client ")
    @pytest.mark.description(f"Go to Select Admin panel >> click Home >> click bookkeeping >> go for Client >> Asset")


    def test_19_Expense_claims(self):
        client_section = Asset(driver=self.driver)
        time.sleep(.2)

        client_section.Select_Search()
        time.sleep(5)
        client_section.Enter_Company()
        time.sleep(.2)
        client_section.Click_Company()
        time.sleep(.2)
        time.sleep(3)
        client_section.Click_Input()
        time.sleep(.2)

        client_section.Click_Asset()
        time.sleep(.2)

        client_section.Click_Add_Assets()
        time.sleep(.2)
        client_section.Asset_Name()
        time.sleep(.2)
        client_section.Purchase()
        time.sleep(.2)
        client_section.Select_Account()
        time.sleep(.2)
        client_section.Select_Supplier_Assets()
        time.sleep(.2)
        client_section.Enter_Rate_Assets()
        time.sleep(.2)
        client_section.Save_Asset()
        time.sleep(.2)


    def test_20_Add_Disposed_asset(self):
        client_section = Asset(driver=self.driver)
        time.sleep(.2)

        # client_section.Select_Business()
        # time.sleep(3)
        # client_section.Click_Input()
        # time.sleep(.2)
        #
        # client_section.Click_Asset()
        # time.sleep(.2)

        client_section.Disposed()
        time.sleep(.2)
        client_section.Add_Disposed()
        time.sleep(.2)
        client_section.Select_Asset()
        time.sleep(.2)
        client_section.Sales_proceeds()
        time.sleep(.2)
        client_section.Payment_Method()
        time.sleep(.2)
        client_section.Customer()
        time.sleep(.2)
        client_section.Save_Disposed()
        time.sleep(.2)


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