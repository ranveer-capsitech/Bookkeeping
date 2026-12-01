import unittest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from configReader import ConfigReader
import pyscreenrec
from pathlib import Path
from datetime import datetime

from Pages.Credit_NotesPage import Credit_Notes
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
    @pytest.mark.description(f"Go to Select Admin panel >> click Home >> click bookkeeping >> go for Client >> click on sell>> credit_notes_section")

    def test_04_Credit_Notes(self):

        credit_notes_section = Credit_Notes(driver=self.driver)

        # Open company
        credit_notes_section.Select_Search()
        time.sleep(.2)
        credit_notes_section.Enter_Company()
        time.sleep(.2)
        credit_notes_section.Click_Company()
        time.sleep(.2)

        # Open Credit Notes
        credit_notes_section.Click_Input()
        time.sleep(.2)




        credit_notes_section.Click_Sales()
        time.sleep(.2)



        credit_notes_section.Click_Credit_Notes()
        time.sleep(.2)

        credit_notes_section.Add_Credit_Note()
        time.sleep(.2)


        # Fill credit note form
        credit_notes_section.Select_Customer_for_Credit_Note()
        time.sleep(.2)
        credit_notes_section.Invoice_ref()
        time.sleep(.2)
        credit_notes_section.Add_Attachment()
        time.sleep(.2)
        credit_notes_section.Enter_Discount()
        time.sleep(.2)
        credit_notes_section.Click_Enter_Notes()
        time.sleep(.2)
        credit_notes_section.Enter_Notes()
        time.sleep(.2)

        # Save credit note
        credit_notes_section.Save_Credit_Notes()
        time.sleep(.2)
        credit_notes_section.Click_Save_Button()
        time.sleep(.2)
        credit_notes_section.wait_for_loader_to_disappear()
        time.sleep(.2)

        # Validate listing
        credit_notes_section.Enter_Search()
        time.sleep(.2)
        credit_notes_section.Remove_Search()
        time.sleep(.2)
        credit_notes_section.wait_for_loader_to_disappear()
        credit_notes_section.wait_for_spinner_to_disappear()
        time.sleep(.2)

        # Validate date filter
        credit_notes_section.Change_Date_Calendar()
        time.sleep(.2)
        credit_notes_section.wait_for_loader_to_disappear()
        time.sleep(.2)

        # Validate sorting/filter
        credit_notes_section.Select_Filter()
        time.sleep(.2)
        credit_notes_section.wait_for_loader_to_disappear()
        time.sleep(.2)

        # Download credit note
        credit_notes_section.Download_Invoice()
        time.sleep(.2)

        print("Credit note workflow completed successfully.")
        time.sleep(.2)
        #
        # credit_notes_section.Select_Search()
        # time.sleep(5)
        # credit_notes_section.Enter_Company()
        # time.sleep(.2)
        # credit_notes_section.Click_Company()
        # time.sleep(.2)
        #
        #
        # credit_notes_section.Click_Input()
        # time.sleep(.2)
        # credit_notes_section.Click_Sales()
        # time.sleep(.2)
        # credit_notes_section.Click_Credit_Notes()
        # time.sleep(.2)
        # credit_notes_section.Add_Credit_Note()
        # time.sleep(.2)
        # credit_notes_section.Select_Customer_for_Credit_Note()
        # time.sleep(.2)
        # credit_notes_section.Invoice_ref()
        # time.sleep(.2)
        # credit_notes_section.Add_Attachment()
        # time.sleep(.2)
        # credit_notes_section.Enter_Discount()
        # time.sleep(.2)
        # credit_notes_section.Click_Enter_Notes()
        # time.sleep(.3)
        # credit_notes_section.Enter_Notes()
        # time.sleep(.2)
        # credit_notes_section.Save_Credit_Notes()
        # time.sleep(.2)
        # # credit_notes_section.Paid_From()
        # # time.sleep(.2)
        # # credit_notes_section.Save_Credit_Notes()
        # # time.sleep(.2)
        # # credit_notes_section.Paid_From()
        # # time.sleep(.2)
        # credit_notes_section.Click_Save_Button()
        # time.sleep(.2)
        #
        # credit_notes_section.wait_for_loader_to_disappear()
        # time.sleep(.2)
        #
        # credit_notes_section.Enter_Search()
        # time.sleep(.5)
        # credit_notes_section.Remove_Search()
        # time.sleep(.2)
        # credit_notes_section.wait_for_loader_to_disappear()
        # time.sleep(.2)
        # credit_notes_section.wait_for_spinner_to_disappear()
        # time.sleep(.2)
        #
        # credit_notes_section.Change_Date_Calendar()
        # time.sleep(1)
        # credit_notes_section.wait_for_loader_to_disappear()
        # time.sleep(.2)
        #
        # credit_notes_section.Select_Filter()
        # time.sleep(.2)
        # # credit_notes_section.Hide_Reports()
        # # time.sleep(.2)
        # # credit_notes_section.Change_Pagination()
        # # credit_notes_section.wait_for_loader_to_disappear()
        # # time.sleep(.2)
        #
        # credit_notes_section.Download_Invoice()
        # time.sleep(2)
        #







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



