import unittest
import time
import pyscreenrec
from pathlib import Path
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from Pages.VatPage import Vat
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

#-------------------------------------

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

#-----------------------------------------------------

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
    @pytest.mark.description(f"Go to Select Admin panel >> click Home >> click bookkeeping >> go for Client >> Vat and HMRC Authentication")



    def test_15_2_HMRC_Authentication_for_Vat_Return(self):
        client_section = Vat(driver=self.driver)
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


        client_section. Vat_Return_Section()
        time.sleep(.2)

        client_section.Handle_MTD_Or_Reauthorized()
        time.sleep(.2)


        client_section.Click_Continue()
        time.sleep(.2)
        client_section.Click_HMRC_Online()
        time.sleep(.2)
        client_section.Click_Test_User_Credentials()
        time.sleep(.2)
        client_section.Scroll_Down_Page()
        time.sleep(.2)
        client_section.Click_Radio_Organization()
        time.sleep(.2)
        client_section. Click_Create()
        time.sleep(.2)
        client_section.Get_User_ID()
        time.sleep(.2)
        client_section.Get_User_Pass()
        time.sleep(.2)
        client_section.Get_Vat_Registration_Date()
        time.sleep(.2)
        client_section.Get_Vat_Registration()
        time.sleep(.2)

        user_id = client_section.Get_User_ID()
        pass_id = client_section.Get_User_Pass()
        formatted_date = client_section.Get_Vat_Registration_Date()
        vat_number = client_section.Get_Vat_Registration()


        client_section.Switch_Back_And_Enter_User_ID(user_id)
        time.sleep(.3)

        client_section. Enter_Password(pass_id)
        time.sleep(.2)
        client_section.Click_SignIn_Button()
        time.sleep(.2)
        client_section.Give_Permission()
        time.sleep(.3)


        client_section.Store_Current_Vat_Page_URL()

        client_section.Verify_And_Return_To_Expected_Vat_Page()
        time.sleep(.2)
        client_section.wait_for_loader_to_disappear()
        time.sleep(.2)

#------------------------------------------------------HMRC Completed---------------------------------------------------

        client_section.Click_Edit()
        time.sleep(.3)
        client_section.Enter_Vat_Registration_Date(formatted_date)
        time.sleep(.3)
        client_section.Enter_Vat_Registration_Number(vat_number)
        time.sleep(.3)
        client_section.Click_Save()
        time.sleep(2)

#------------------------------Edit vat details ----------------------------------------------------------------------------


        client_section.Click_VAT_return()
        time.sleep(.2)


        client_section.Select_Obligations()
        time.sleep(.2)
        client_section.Save_Vat()
        time.sleep(.2)

        client_section.Refresh_Page()
        time.sleep(2)

        client_section.Edit_Vat_Return()
        time.sleep(.2)

        client_section. Click_Import()
        time.sleep(1)

        client_section.Send_Button()
        time.sleep(.2)

        client_section.Enter_Reviewer()
        time.sleep(.2)

        remarks = "Please review and approve this VAT return."
        client_section.Enter_Remarks(remarks)
        time.sleep(.2)
        client_section.Add_Attachment()
        time.sleep(.2)
        client_section.Save_Request()
        time.sleep(.2)
        client_section.Click_Review()
        time.sleep(.2)


#-----------------------------------------------------------------------------------


        client_section.Click_Download_working()
        time.sleep(.2)
        client_section.Click_Reject_Button()
        time.sleep(.2)
        client_section.Click_Reason_Drop_Down()
        time.sleep(.2)
        client_section.Enter_Remark_Text("only for testing")
        time.sleep(.2)
        client_section.Click_Reject_Reason()
        time.sleep(2)

        client_section.Click_Send_Again()
        time.sleep(.2)


        client_section.Enter_Reviewer()
        time.sleep(.2)
        remarks = "Please review and approve this VAT return."
        client_section.Enter_Remarks(remarks)
        time.sleep(.2)
        client_section.Add_Attachment()
        time.sleep(.2)
        client_section.Save_Request()
        time.sleep(.2)
        client_section.Click_Review()
        time.sleep(.2)

#----------------------------------------------------------------------------


        client_section.Click_Next()
        time.sleep(.2)
        client_section.Click_Approve()
        time.sleep(.2)
        client_section.Click_Yes()
        time.sleep(.2)
        client_section.E_Sign()
        time.sleep(.2)
        client_section.wait_for_loader_to_disappear()


        #---------------------------------changes-----------------------------------------------------------------------

        client_section.Click_Pending()
        time.sleep(.2)

        client_section.Select_Drop_Down()
        time.sleep(.2)
        client_section.Enter_Remark()
        time.sleep(.2)
        client_section.Submit()
        time.sleep(.2)


        client_section.Back_Button_For_Verify()
        time.sleep(.2)



        #----- After revoke submit click on edit icon ------------------------------------------------------------------

        client_section.Edit_Vat_Return()
        time.sleep(.2)


        client_section.Send_Button()
        time.sleep(.2)

        client_section.Enter_Reviewer()
        time.sleep(.2)


        remarks = "Please review and approve this VAT return."
        client_section.Enter_Remarks(remarks)
        time.sleep(.2)
        client_section.Add_Attachment()
        time.sleep(.2)
        client_section.Save_Request()
        time.sleep(.2)
        client_section.Click_Review()
        time.sleep(.2)


        #--- Direct use next button ...not apply reject process

        client_section.Click_Next()
        time.sleep(.2)
        client_section.Click_Approve()
        time.sleep(.2)
        client_section.Click_Yes()
        time.sleep(.2)
        client_section.E_Sign()
        time.sleep(.2)




        #--- Again go for click on pending

        client_section.Click_Pending()
        time.sleep(.2)




        ## client_section.Back_Button_For_Verify()#
        # #time.sleep(.2)
        ## client_section.Click_View_Button()#
        # #time.sleep(.2)
        # #client_section.Click_Send_Button()#
        ## time.sleep(.2)

        client_section.Click_Drop_Down_Status()
        time.sleep(.2)
        client_section.Enter_Remark()
        time.sleep(.2)
        client_section.Submit()
        time.sleep(.2)



        ## client_section.Back_Button_For_Verify()#
       # # time.sleep(.2)#
       # # client_section.Click_First_Edit_Button()#
       # # time.sleep(.2)#


        #----------------------------------------------------------------------------------------------------------------

        client_section.Click_email_options()
        time.sleep(.2)

        client_section.Send_mail()
        time.sleep(.2)


        client_section.Mail_Form()
        time.sleep(.2)




        client_section.Click_Review_Mail_New_Tab()
        time.sleep(4)



        client_section.Click_Get_OTP()
        time.sleep(.2)

        client_section.Enter_OTP()
        time.sleep(.2)

        client_section.Proceed_Securely()
        time.sleep(.2)
        client_section.Click_Accept()
        time.sleep(.2)
        client_section.Enter_Name_Signature()
        time.sleep(.2)
        client_section.Click_Sing_Button()
        time.sleep(.2)
        client_section.Click_Okay_And_Return_To_Previous_Tab()
        time.sleep(1)
        client_section.Refresh_Page()
        time.sleep(2)


        client_section.Click_Submit()
        time.sleep(.2)
        client_section.Click_Submit()
        time.sleep(.2)


        client_section.Click_Yes()
        time.sleep(.2)
        client_section.Download_Response()
        time.sleep(.2)

        client_section. Click_Cancel_Vat_Submission_Pop_up()
        time.sleep(.2)
        client_section.Click_Back_Button()
        time.sleep(.2)


        client_section.Three_dot()
        time.sleep(.2)
        client_section.Click_Download_Report()
        time.sleep(.2)

        client_section.Click_mail_icon_after_submit()
        time.sleep(.2)
        client_section.Mail_Form()
        time.sleep(.2)
        client_section.Send_Button()
        time.sleep(.2)
       # # client_section.Click_Send_submit_mail()
       # # time.sleep(.2)


        client_section.Send_Anyway_Button()
        time.sleep(.5)


# ------------------------------Go - to - CRM ---------------------------------------------------------------------------


        client_section.Click_On_Menu()
        time.sleep(.2)
        client_section.Select_CRM()
        time.sleep(1)
        client_section.wait_for_loader_to_disappear()
        time.sleep(1)

        client_section.Select_E_Signature()
        time.sleep(1)
        client_section.Enter_in_Search()
        time.sleep(1)
        client_section.Click_1st_Ref()
        time.sleep(.5)
        client_section.Click_Title_Company()
        time.sleep(.5)
        client_section.Click_Document()
        time.sleep(.5)
        client_section.Click_Vat_Return_Folder()
        time.sleep(.5)
        client_section.Click_Year_Folder()
        time.sleep(.5)
        client_section.Click_Period_Folder()
        time.sleep(.2)
        client_section.Click_first_file()
        time.sleep(.2)
        client_section.Click_Download_File()
        time.sleep(2)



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