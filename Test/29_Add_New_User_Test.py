import time
import unittest
import pyscreenrec
from pathlib import Path
from datetime import datetime

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from Add_User_Page import User


from configReader import ConfigReader
from Pages.LoginPage import loginPage


class Login(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """
        This method runs only once before all test methods
        inside this class.
        """

        chrome_options = Options()

        # 1 = Allow notifications
        # 2 = Block notifications
        prefs = {
            "profile.default_content_setting_values.notifications": 1
        }

        chrome_options.add_experimental_option("prefs", prefs)
        chrome_options.add_argument("--start-maximized")

        cls.driver = webdriver.Chrome(options=chrome_options)

        # Prefer explicit waits inside page methods.
        # Keep implicit wait small.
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
    def login(cls):
        """
        Login and open the Bookkeeping section once.
        """

        driver = cls.driver

        config = ConfigReader(
            r"C:\Users\CT_USER\PycharmProjects\BOOKKEEPING"
            r"\config.properties"
        )

        login_page = loginPage(driver)

        driver.get(
            config.get_value("DEFAULT", "URL")
        )

        login_page.enter_username(
            config.get_value("DEFAULT", "USERNAME")
        )

        time.sleep(1)

        login_page.enter_password(
            config.get_value("DEFAULT", "Password")
        )

        time.sleep(1)

        login_page.click_sign_in_button()

        time.sleep(5)

        login_page.Click_On_Menu()

        time.sleep(0.5)

        login_page.Click_Bookkeeping()

        time.sleep(0.5)



        print("Login and Bookkeeping navigation completed.")



#-----------------------------------------------------------------------------------------------------------------------
    @pytest.mark.navigation(
        "Login >> Admin Dashboard >> Bookkeeping >> Input >>Expense claims>> Add new User"
    )
    @pytest.mark.description(
        "Select company and create a new User"
    )
    def test_29_Add_New_User(self):
        """
        Complete dependent workflow:
        1. Search company
        2. Select company
        3. Open Expense Claims
        4. Create new user
        5. Save user
        """

        expense_claims_page = User(driver=self.driver)

        # Open company
        expense_claims_page.Select_Search()
        expense_claims_page.Enter_Company()
        expense_claims_page.Click_Company()

        # Open Expense Claims
        expense_claims_page.Click_Input()
        expense_claims_page.Click_Expense_Claims()

        # Create user
        expense_claims_page.User_Section()
        expense_claims_page.Click_Add_User()
        expense_claims_page.Click_Name_Field()
        expense_claims_page.Select_Title()
        expense_claims_page.Enter_name()
        expense_claims_page.Enter_Ni_Number()

        # Save user
        expense_claims_page.Save_User()
        expense_claims_page.wait_for_loader_to_disappear()

        print("New user created successfully.")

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