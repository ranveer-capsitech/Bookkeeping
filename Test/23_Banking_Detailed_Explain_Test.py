import unittest
import time
import pyscreenrec
from pathlib import Path
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from Pages. Banking_Detailed_MoneyOut_Page import Banking_detailed_explaination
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

    @pytest.mark.navigation("Login >> Admin Dashboard >> Bookkeeping >> Client ")
    @pytest.mark.description(f"Go to Select Admin panel >> click Home >> click bookkeeping >> go for Client >> click on sell")


    def test_04_Go_Client_Sell(self):
        client_section = Banking_detailed_explaination(driver=self.driver)
        time.sleep(.2)
        #
        client_section. Select_Search()
        time.sleep(5)
        client_section.Enter_Company()
        time.sleep(.2)
        client_section.Click_Company()
        time.sleep(.2)


        # client_section.Click_Input()
        # time.sleep(.2)
        #
        #
        # client_section.Click_Sales()
        # time.sleep(.2)
        #
        # client_section.Add_Invoice()
        # time.sleep(.2)
        # client_section.Select_Customer_Keyboard()
        # time.sleep(.2)
        #
        # client_section.Add_Attachment()
        # time.sleep(.2)
        #
        # client_section.Select_item_sale()
        # time.sleep(.5)
        #
        #
        # client_section.Enter_Discount()
        # time.sleep(.3)
        #
        #
        # client_section.Click_Save()
        # time.sleep(2)
        # client_section.wait_for_loader_to_disappear()
        # time.sleep(2)
        #
        #
        # #---------------------------------------------------------------------------------------------------------------
        #
        # client_section.Click_Purchases()
        # time.sleep(.5)
        # time.sleep(.2)
        #
        # client_section.Add_Invoice()
        # time.sleep(.2)
        # client_section.Select_Customer()
        # time.sleep(.2)
        #
        # client_section.Add_Attachment()
        # time.sleep(.2)
        # client_section.Enter_Discount()
        # time.sleep(.2)
        #
        #
        # client_section.Select_item_purchase()
        # time.sleep(.5)
        # client_section.Enter_amount()
        # time.sleep(2)
        # client_section.Save_Services()
        # time.sleep(2)
        # client_section.wait_for_loader_to_disappear()
        # time.sleep(2)

#
# #---------------------------------------------------------banking-----------------------------------------------------
                                         #--------------added 1st bank------------------------

        client_section.Banking_Section()
        time.sleep(.2)
        client_section.wait_for_loader_to_disappear()
        time.sleep(.2)

        client_section.Account()
        time.sleep(.2)
        client_section.Select_Account_Type()
        time.sleep(.2)
        client_section.Select_Bank()
        time.sleep(.2)
        client_section.Enter_Credit_Card()
        time.sleep(.2)

        client_section.Save_Credit_card()
        time.sleep(.2)
        client_section.wait_for_loader_to_disappear()
        time.sleep(.2)

                                       # --------------added 2nd bank------------------------

        client_section.Account()
        time.sleep(.2)

        client_section.Select_Account_Type_Wallet()
        time.sleep(.2)
        client_section.Select_Bank()
        time.sleep(.2)
        client_section.Enter_Merchant_ID()
        time.sleep(.2)
        client_section.Sort_Code()
        time.sleep(.2)
        client_section.Save_Wallet()
        time.sleep(.2)


        #-----------------------------------------select wallet account and directly added manul transactions-------------------------------------------------

        client_section.Click_Saved_Wallet_Account()
        time.sleep(.2)
        client_section.Manually_Click_Here()
        time.sleep(.2)
        client_section.Enter_Date()
        time.sleep(1)
        client_section.Enter_Description()
        time.sleep(1)
        client_section.Enter_Money_Out()
        time.sleep(1)
        client_section.Click_Save_Manual_Transaction()
        time.sleep(.2)
        client_section.wait_for_loader_to_disappear()
        time.sleep(.2)



        # client_section.Click_On_Bank_URl()
        # time.sleep(.2)
        # client_section.Click_Saved_Wallet_Account()
        # time.sleep(.2)


        # client_section.Manually_Click_Here()
        # time.sleep(.2)

        client_section.Add_Manual_Transaction()
        time.sleep(1)


        client_section.Enter_Date()
        time.sleep(1)
        client_section.Enter_Description()
        time.sleep(1)
        client_section.Enter_Money_In()
        time.sleep(.2)
        # client_section.Enter_Money_Out()
        # time.sleep(1)
        client_section.Click_Save_Manual_Transaction()
        time.sleep(.2)
        client_section.wait_for_loader_to_disappear()
        time.sleep(.2)
        client_section.Click_On_Bank_URl()
        time.sleep(.2)




#-----------------------------------------------------------------------------------------------------------------------

        client_section.Click_Credit_Account()
        time.sleep(.2)

        client_section.Click_Import()
        time.sleep(.2)
        client_section.Click_Templet()
        time.sleep(.2)
        client_section.Click_Upload_File()
        time.sleep(.2)
        client_section.Upload_Import()
        time.sleep(.2)
        client_section.Click_Next()
        time.sleep(.2)

        client_section.wait_for_loader_to_disappear()
        time.sleep(.2)


        client_section.Add_Manual_Transaction()
        time.sleep(1)
        client_section.Enter_Date()
        time.sleep(1)
        client_section.Enter_Description()
        time.sleep(1)
        client_section.Enter_Money_Out()
        time.sleep(1)
        client_section.Click_Save_Manual_Transaction()
        time.sleep(.2)

        client_section.wait_for_loader_to_disappear()
        time.sleep(.2)

        client_section.Add_Manual_Transaction()
        time.sleep(1)
        client_section.Enter_Date()
        time.sleep(1)
        client_section.Enter_Description()
        time.sleep(1)
        client_section.Enter_Money_Out()
        time.sleep(1)
        client_section.Click_Save_Manual_Transaction()
        time.sleep(.2)

        client_section.wait_for_loader_to_disappear()
        time.sleep(.2)

        client_section.Add_Manual_Transaction()
        time.sleep(1)
        client_section.Enter_Date()
        time.sleep(1)
        client_section.Enter_Description()
        time.sleep(1)
        client_section.Enter_Money_Out()
        time.sleep(1)
        client_section.Click_Save_Manual_Transaction()
        time.sleep(.2)
#

        #---------------------------------------------------------------------------------------------------------------

        client_section.Money_Out_Value()
        time.sleep(.2)
        client_section.Click_Find_Match()
        time.sleep(.2)
        client_section.Click_Contact_Dropdown_For_Money_Out()
        time.sleep(1)
        # client_section.Click_Attachment_Icon()
        # time.sleep(1)
        # client_section.Drag_Drop_File()
        # time.sleep(1)
        client_section.wait_for_loader_to_disappear()
        time.sleep(1)
        client_section.Select_Claims()
        time.sleep(1)
        client_section.Enter_Allocated_Amount()
        time.sleep(.2)
        client_section.Click_Match()
        time.sleep(.2)




        #------------------------------------------------

        client_section.Click_Explain()
        time.sleep(.2)
        client_section.Contact_Name_Dropdown()
        time.sleep(.2)
        client_section.Select_Account_Head()
        time.sleep(.2)
        client_section.Explain_Submit_Button()
        time.sleep(2)


        #-------------------------------------------------



        client_section.Click_Transfer_Section()
        time.sleep(1)
        client_section.Select_Transfer_Account_Dropdown(

        )
        client_section.Transfer_Submit_Button()
        time.sleep(.2)
        client_section.wait_for_loader_to_disappear()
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


#---------------------------------------------2nd-----------------------------------------------------------------------


#         client_section.Click_Input()
#         time.sleep(.2)
#
#         client_section.Click_Sales()
#         time.sleep(.2)
#
#         client_section.Add_Invoice()
#         time.sleep(.2)
#         client_section.Select_Customer_Keyboard()
#         time.sleep(.2)
#
#         client_section.Add_Attachment()
#         time.sleep(.2)
#
#         client_section.Select_item_sale()
#         time.sleep(.5)
#
#         client_section.Enter_Discount()
#         time.sleep(.3)
#
#         client_section.Click_Save()
#         time.sleep(2)
#         client_section.wait_for_loader_to_disappear()
#         time.sleep(2)
#
#         #________________purchases---------------------------------------------
#
#         client_section.Click_Purchases()
#         time.sleep(.5)
#         time.sleep(.2)
#
#         client_section.Add_Invoice()
#         time.sleep(.2)
#         client_section.Select_Customer()
#         time.sleep(.2)
#
#         client_section.Add_Attachment()
#         time.sleep(.2)
#         client_section.Enter_Discount()
#         time.sleep(.2)
#
#         client_section.Select_item_purchase()
#         time.sleep(.5)
#         client_section.Enter_amount()
#         time.sleep(2)
#         client_section.Save_Services()
#         time.sleep(2)
#         client_section.wait_for_loader_to_disappear()
#         time.sleep(2)
#
#
# #---------------------------------------------------------
#
#         client_section.Banking_Section()
#         time.sleep(.2)
#         client_section.wait_for_loader_to_disappear()
#         time.sleep(.2)
#
#         client_section.Account()
#         time.sleep(.2)
#         client_section.Select_Account_Type()
#         time.sleep(.2)
#         client_section.Select_Bank()
#         time.sleep(.2)
#         client_section.Enter_Credit_Card_2nd()
#         time.sleep(.2)
#
#         client_section.Save_Credit_card()
#         time.sleep(.2)
#
#
#         # -----------------------------------------------------------------------------------------------------------------------
#
#         client_section.Click_Credit_Account()
#         time.sleep(.2)
#
#         client_section.Click_Import()
#         time.sleep(.2)
#         client_section.Click_Templet()
#         time.sleep(.2)
#         client_section.Click_Upload_File()
#         time.sleep(.2)
#         client_section.Upload_Import()
#         time.sleep(.2)
#         client_section.Click_Next()
#         time.sleep(.2)
#

#         client_section.wait_for_loader_to_disappear()
#         time.sleep(.2)
#
#
#         client_section.Click_Back_Button()
#         time.sleep(.2)
#
#         client_section.wait_for_loader_to_disappear()
#         time.sleep(.2)
# #-------------------------------------------------------------------------------------------------------------------
#
#
#         client_section.Add_Manual_Transaction()
#         time.sleep(1)
#         client_section.Enter_Date()
#         time.sleep(1)
#         client_section.Enter_Description()
#         time.sleep(1)
#         client_section.Enter_Money_In()
#         time.sleep(1)
#         client_section.Click_Save_Manual_Transaction()
#         time.sleep(.2)
#
#         client_section.wait_for_loader_to_disappear()
#         time.sleep(.2)
#
#         client_section.Add_Manual_Transaction()
#         time.sleep(1)
#         client_section.Enter_Date()
#         time.sleep(1)
#         client_section.Enter_Description()
#         time.sleep(1)
#         client_section.Enter_Money_In()
#         time.sleep(1)
#         client_section.Click_Save_Manual_Transaction()
#         time.sleep(.2)
#
#         client_section.wait_for_loader_to_disappear()
#         time.sleep(.2)
#
#         client_section.Add_Manual_Transaction()
#         time.sleep(1)
#         client_section.Enter_Date()
#         time.sleep(1)
#         client_section.Enter_Description()
#         time.sleep(1)
#         client_section.Enter_Money_In()
#         time.sleep(1)
#         client_section.Click_Save_Manual_Transaction()
#         time.sleep(.2)
#
#         client_section.wait_for_loader_to_disappear()
#         time.sleep(.2)
#
#
#
#
#         client_section.Money_Out_Value()
#         time.sleep(.2)
#         client_section.Click_Find_Match()
#         time.sleep(.2)
#         client_section.Click_Contact_Dropdown_For_Money_In()
#         time.sleep(1)
#
#         client_section.wait_for_loader_to_disappear()
#         time.sleep(1)
#         client_section.Select_Claims()
#         time.sleep(1)
#         client_section.Enter_Allocated_Amount()
#         time.sleep(.2)
#         client_section.Click_Match()
#         time.sleep(.2)
#
#         # ------------------------------------------------
#         #
#         client_section.Click_Explain()
#         time.sleep(.2)
#         client_section.Contact_Name_Dropdown()
#         time.sleep(.2)
#         client_section.Select_Account_Head()
#         time.sleep(.2)
#         client_section.Explain_Submit_Button()
#         time.sleep(2)
#
#         # -------------------------------------------------
#
#
#
#         client_section.Click_Transfer_Section()
#         time.sleep(1)
#         client_section.Select_Transfer_Account_Dropdown()
#         time.sleep(1)
#         client_section.Transfer_Submit_Button()
#         time.sleep(.2)
#
#
#








