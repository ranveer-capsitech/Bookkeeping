import unittest
import time
from selenium import webdriver
import pyscreenrec
from pathlib import Path
from datetime import datetime
from selenium.webdriver.chrome.options import Options
from configReader import ConfigReader
from Pages.Client_SellPage import ClientSell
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

    @pytest.mark.navigation("Login >> Admin Dashboard >> Bookkeeping >> Client ")
    @pytest.mark.description(f"Go to Select Admin panel >> click Home >> click bookkeeping >> go for Client >> click on sell")


    def test_04_Go_Client_Sell(self):
        """
               Complete dependent workflow:
               1. Search company
               2. Select company
               3. Open Sell section
               4. Create a new invoice
               5. Save invoice-- By: - Ranveer
               6. check search
               7. calendar
               8 shorting
               9. Bad Debts

               """
        client_section = ClientSell(driver=self.driver)
        time.sleep(.2)

        client_section. Select_Search()
        time.sleep(5)
        client_section.Enter_Company()
        time.sleep(.2)
        client_section.Click_Company()
        time.sleep(.2)
        client_section.Click_Input()
        time.sleep(.2)
        client_section.Click_Sales()
        time.sleep(.2)



    @pytest.mark.description(f"Go to Select Admin panel >> click Home >> click bookkeeping >> go for Client >> click on sell >> invoice")


    def test_05_Add_New_Invoice(self):
        client_section = ClientSell(driver=self.driver)



        # Create invoice
        client_section.Add_Invoice()
        time.sleep(.2)
        client_section.Select_Customer_Keyboard()
        time.sleep(.2)
        client_section.Add_Attachment()
        time.sleep(.2)
        client_section.Select_item_sale()
        time.sleep(.2)
        client_section.Enter_Discount()
        time.sleep(.2)
        client_section.Click_Save()
        time.sleep(.2)

        # Wait only until save processing completes
        client_section.wait_for_loader_to_disappear()
        time.sleep(.2)

        # Invoice listing validations
        client_section.Enter_Search()
        time.sleep(.2)
        client_section.Remove_Search()
        time.sleep(.2)
        client_section.wait_for_loader_to_disappear()
        time.sleep(.2)
        client_section.wait_for_spinner_to_disappear()
        time.sleep(.2)

        client_section.Change_Date_Calendar()
        time.sleep(.2)
        client_section.wait_for_loader_to_disappear()
        time.sleep(.2)

        client_section.Select_Filter()
        time.sleep(.2)
        client_section.Hide_Reports()
        time.sleep(.2)
        client_section.Change_Pagination()
        time.sleep(.2)
        client_section.wait_for_loader_to_disappear()
        time.sleep(.2)

        # Clone invoice
        client_section.Click_Three_Dot()
        time.sleep(.2)
        client_section.Click_Clone()
        time.sleep(.2)
        client_section.Clone_Save()
        time.sleep(.2)
        client_section.wait_for_loader_to_disappear()
        time.sleep(.2)

        # Mark as bad debt
        client_section.Click_Three_Dot()
        time.sleep(.2)
        client_section.Bad_Debts()
        time.sleep(.2)
        client_section.Bad_Debts_Save()
        time.sleep(.2)
        client_section.wait_for_loader_to_disappear()
        time.sleep(.2)

        # Download invoice

        client_section.Download_Invoice()
        time.sleep(.5)

        print("Invoice workflow completed successfully.")



    #     client_section = ClientSell(driver=self.driver)
    #
    #     client_section.Add_Invoice()
    #     time.sleep(.2)
    #     client_section.Select_Customer_Keyboard()
    #     time.sleep(.2)
    #
    #     client_section.Add_Attachment()
    #     time.sleep(.2)
    #
    #     client_section.Select_item_sale()
    #     time.sleep(.5)
    #
    #     client_section.Enter_Discount()
    #     time.sleep(.3)
    #     # client_section.Click_Enter_Notes()
    #     # time.sleep(.3)
    #     # client_section.Enter_Notes()
    #     # time.sleep(.3)
    #
    #     client_section.Click_Save()
    #     time.sleep(2)
    #
    # #-------------------------------------------------------------------------------------------------------------------
    #
    #     client_section.wait_for_loader_to_disappear()
    #     time.sleep(.2)
    #
    #     client_section.Enter_Search()
    #     time.sleep(.5)
    #     client_section. Remove_Search()
    #     time.sleep(.2)
    #     client_section.wait_for_loader_to_disappear()
    #     time.sleep(.2)
    #     client_section.wait_for_spinner_to_disappear()
    #     time.sleep(.2)
    #
    #     client_section.Change_Date_Calendar()
    #     time.sleep(1)
    #     client_section.wait_for_loader_to_disappear()
    #     time.sleep(.2)
    #
    #     client_section.Select_Filter()
    #     time.sleep(.2)
    #     client_section.Hide_Reports()
    #     time.sleep(.2)
    #     client_section.Change_Pagination()
    #     client_section.wait_for_loader_to_disappear()
    #     time.sleep(.2)
    #
    #     client_section.Click_Three_Dot()
    #     time.sleep(.2)
    #     client_section.Click_Clone()
    #     time.sleep(.2)
    #     client_section.Clone_Save()
    #     time.sleep(.5)
    #     client_section.wait_for_loader_to_disappear()
    #     time.sleep(.2)
    #     client_section.Click_Three_Dot()
    #     time.sleep(.2)
    #     client_section.Bad_Debts()
    #     time.sleep(.2)
    #     client_section.Bad_Debts_Save()
    #     time.sleep(2)
    #     client_section.wait_for_loader_to_disappear()
    #     time.sleep(.2)
    #     client_section.Download_Invoice()
    #     time.sleep(.2)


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





