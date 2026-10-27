
import pyautogui
from faker import Faker
import time

from selenium.common import StaleElementReferenceException, TimeoutException, ElementClickInterceptedException
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime, timedelta


fake = Faker()
random_first_name = fake.first_name()
random_last_name = fake.last_name()
full_name = f"{random_first_name} {random_last_name}"
date_time_value = datetime.now().strftime('%d/%m/%Y %I:%M %p')
tomorrow_date = datetime.today() + timedelta(days=1)
formatted_date = tomorrow_date.strftime("%d-%m-%y")

random_item_name = fake.word().capitalize() + " " + fake.word().capitalize()

random_email = fake.email()
random_email1 = fake.email()
random_indian_phone = fake.phone_number()
random_indian_phone_1 = fake.phone_number()
dob = fake.date_of_birth(minimum_age=18)
formatted_dob = dob.strftime('%d/%m/%Y')


class Vat:

    def __init__(self, driver):
        self.wait = WebDriverWait(driver, 50)
        self.driver = driver
        self.expected_vat_page_url = None


# ------------------------ WebElements of admin for Client sell.--------------------------------------------------------

        self.search = (By.XPATH,
                       "//div[contains(@class,'ms-SearchBox-iconContainer')]/following-sibling::input[@placeholder='Search...']")

        self.click_company = (By.XPATH, "//a[@title='DARSAH LTD' and contains(@href,'/books/clients/')]")
        self.click_input_drop_down = (By.XPATH,
                                      "//div[contains(@class, 'ms-NavItemName') and normalize-space(.)='Inputs']")

        self.vat_return_section  = (By.XPATH, "//div[contains(text(),'VAT returns')]")

        self.click_enable_MTD =(By.XPATH, "//span[normalize-space()='Enable MTD']/ancestor::button[1]")
        self.click_reauthorized = (By.XPATH, "//span[normalize-space()='Re-authorise']/ancestor::button[1]")

        self.click_continue = (By.XPATH, "  (//a[normalize-space()='Continue'])[1]")
        self.click_HMRC_online = (By.XPATH, "(//a[normalize-space()='Sign in to the HMRC online service'])[1]")
        self.click_user_credentials = (By.XPATH, "//a[@href='https://developer.service.hmrc.gov.uk/api-test-user']")
        self.click_organization = (By.XPATH, "//label[@for='Organisation']")
        self.click_create = (By.XPATH, "(//button[normalize-space()='Create'])[1]")
        self.user_id_value = (By.XPATH, "//p[@id='userid-label']/following-sibling::p[1]")
        self.password_id_value = (By.XPATH, "//p[@id='password-label']/following-sibling::p[1]")
        self.vat_registration_date = (By.XPATH, "//p[@id='vatregistrationdate-label']/following-sibling::p[1]")
        self.vat_registration_no = (By.XPATH, "//p[@id='vrn-label']/following-sibling::p[1]")


#----------------------window handling --------------------------------------------------

        self.parent_window = self.driver.current_window_handle
        self.user_id = (By.XPATH, "(//input[@id='userId'])[1]")
        self.pass_id = (By.XPATH, "(//input[@id='password'])[1]")
        self.click_hmrc_submit  = (By.XPATH, "//button[@id='submit']")

        self.give_permission = (By.XPATH, "//button[@id='givePermission']")
        self.success_message = (By.XPATH, "//*[contains(text(),'Setting updated successfully')]")

        self.click_edit = (By.XPATH, "//button[@aria-label='Edit']")
        self.vat_registration_date_input = (By.XPATH, "//label[normalize-space()='Registration date']/following::input[1]")

        self.enter_vat = (By.XPATH, "//label[normalize-space()='VAT number']/following::input[@type='number' and @placeholder='123456789'][1]")
        self.save = (By.XPATH, "//button[.//span[normalize-space()='Save']]")
        self.vat_return = (By.XPATH, "//button[@type='button' and .//span[normalize-space()='VAT return']]")




# -----------------------------------------------------------------------------------------------------------------------
        self.add_vate = (By.XPATH, "//button[.//span[normalize-space()='VAT return']]")

        self.account = (By.XPATH, "//span[normalize-space()='VAT return']")
        self.obligations = (By.XPATH, "//label[normalize-space()='Obligations']/following::div[contains(@id,'react-select')][1]")
        self.save_vat = (By.XPATH,  "//button[.//span[normalize-space()='Save']]")

#-----------------------------------------------------------------------------------------------------------------------
        self.edit_vat_return = (By.XPATH, "//div[@role='row' and .//span[normalize-space()='Draft']]//button[@id='btn-btnEdit']")
        # self.edit_vat_return = (By.XPATH, "/html[1]/body[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/div[1]/div[2]/div[2]/div[2]/div[2]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[8]/div[1]/div[1]/div[1]/button[1]/span[1]/i[1]")

        self.click_import = (By.XPATH, "//span[normalize-space()='Import']/ancestor::button[1]")

        self.upload_input = (By.XPATH, "//input[@type='file' and contains(@accept,'.xlsx')]")


        self.click_send = (By.XPATH, "//span[normalize-space()='Send']/ancestor::button[1]")
        self.enter_reviewer = (By.XPATH, "//label[normalize-space()='Reviewer']/following::input[@role='combobox'][1]")
        # self.add_attachment = (By.XPATH, "//label[@for='files-input']//span[normalize-space()='Working files']")

        self.add_attachment = (By.XPATH, "//button[.//i[@data-icon-name='Attachment']]")
        self.select_form_device = (By.XPATH, "//span[contains(text(),'From Device')]")


        self.save_request = (By.XPATH, "//div[contains(@class,'modal-footer')]//button[.//span[normalize-space()='Save']]")

        self.click_review = (By.XPATH, "//div[contains(@class,'actions')]//button[.//span[normalize-space()='Review']]")

#---------------------------------------------------------------------------------------------------------------------------------------------
        self.click_download_workings = (By.XPATH, "//button[.//span[normalize-space()='Download workings']]")
        self.click_reject_button = (By.XPATH, "//div[contains(@class,'modal-footer')]//button[.//span[normalize-space()='Reject']]")

        self.click_reason_drop_down = (By.XPATH, "//label[normalize-space()='Reason']/following::div[contains(@class,'control')][1]")


        self.remark_iframe = (By.XPATH, "//iframe[contains(@title,'Editor')]")
        self.remark_body = (By.XPATH, "//body")

        self.reject_reason = (By.XPATH, "//label[normalize-space()='Reason']/ancestor::div[1]//following::button[.//span[normalize-space()='Reject']][1]")
        self.click_send_again = (By.XPATH, "//span[text()='Send again']/ancestor::button")


#-----------------------------------------------------------------------------------------------------------------------------------------



        self.click_next = (By.XPATH, "//div[contains(@class,'modal')]//button[.//span[normalize-space()='Next']]")
        self.click_approve = (By.XPATH, "//div[contains(@class,'modal-footer')]//button[.//span[normalize-space()='Approve']]")
        self.click_yes = (By.XPATH, "//div[contains(@class,'Dialog')]//button[.//span[normalize-space()='Yes']]")
        self.e_sign = (By.XPATH, "//div[contains(@class,'actions')]//button[.//span[normalize-space()='E-Sign']]")

        #self.send_mail = (By.XPATH, "//div[contains(@class,'actions')]//button[.//span[normalize-space()='Send mail']]")


        self.send_option_email = (By.XPATH, "//span[@data-automationid='splitbuttonprimary']/parent::button[@title='Send options']")



        # self.send_mail = (By.XPATH, "//span[normalize-space()='Send email again']/ancestor::button[1]")

        self.send_mail = (By.XPATH, "//span[normalize-space()='Send Email']/ancestor::button[1]")

        self.send = (By.XPATH, "//span[normalize-space()='Send']/ancestor::button[1]")

        self.recipient = (By.XPATH, "//label[normalize-space()='To']/following::input[@role='combobox'][1]")
        self.from_mail = (By.XPATH, "//label[normalize-space()='From']/following::div[contains(@class,'singleValue')][1]")

        self.from_mail = (By.XPATH, "//label[normalize-space()='From']/following::div[contains(@class,'control')][1]")
        self.from_mail_input = (By.XPATH, "//label[normalize-space()='From']/following::input[@role='combobox'][1]")

        self.click_mail_icon = (By.XPATH, "//div[normalize-space()='Email']/preceding::button[1]")



        self.review_mail = (By.XPATH,"//div[contains(@class,'current-message')]//a[normalize-space()='Review']")
        self.review_iframe = (By.XPATH, "//iframe[contains(@class,'cke_wysiwyg_frame')]")


        self.click_get_otp = (By.XPATH, "//button[@type='submit' and .//span[normalize-space()='Get OTP']]")
        self.otp_boxes = (By.XPATH, "//input[contains(@aria-label,'OTP character')]")
        self.proceed_securely = (By.XPATH, "//button[@type='button' and .//span[normalize-space()='Proceed Securely']]")
        self.click_accept = (By.XPATH, "//button[contains(@class,'btn-success') and normalize-space()='Accept']")
        self.enter_name_signature = (By.XPATH, "//div[contains(@class,'modal-content')]//input[@name='name' and contains(@class,'form-control')]")
        self.click_sing_button = (By.XPATH, "//button[contains(@class,'btn-primary') and normalize-space()='Sign']")
        self.click_okay = (By.XPATH, "//div[contains(@class,'modal-footer')]//button[normalize-space()='Okay']")
        self.close_cross = (By.XPATH, "//button[contains(@class,'ms-Panel-closeButton')]")



        self.click_submit = (By.XPATH, "//button[.//span[normalize-space()='Submit']]")
        self.download_response = (By.XPATH, "//button[@title='Download response']")






        self.click_download = (By.XPATH, "//div[contains(@class,'modal-header')]//button[@title='Download response']")

        self.send_mail_again = (By.XPATH, "//button[.//span[normalize-space()='Send mail again']]")
        self.click_cross_vat_submission_pop_up = (By.XPATH, "//button[contains(@class,'ms-Button') and contains(@class,'closeButton')]")
        self.click_back_button = (By.XPATH, "//button[.//span[normalize-space()='Back']]")


        self.click_three_dot = (By.XPATH,
                                "//div[@role='row' and .//div[normalize-space()='Submitted']]//button[.//i[@data-icon-name='More']]")
        self.view_hmrc_submission = (By.XPATH, "//span[normalize-space()='View HMRC submission']/ancestor::button[1]")

        self.ero_of_download_report = (By.XPATH, "//span[normalize-space()='Download report']/ancestor::button[1]")
        self.click_vat_return_submit = (By.XPATH, "//button[@id='submit-btn' and .//span[normalize-space()='Submit']]")

        self.click_mail_icon_after_submit = (By.XPATH, "(//i[@data-icon-name='NewMail']/ancestor::button)[1]")
        self.send_submit_mail = (By.XPATH, "(//button[@type='button' and .//span[normalize-space()='Send']])[1]")
        self.send_anyway_button = (By.XPATH, "//span[normalize-space()='Send anyway']/ancestor::button")

        #--------------------go to crm------------------------------------------------------------------------------------

        # self.click_on_menu = (By.XPATH,
        #                       "//button[contains(@class,'Header-button') and @title='Modules']//i[@data-icon-name='Waffle']")

        self.click_on_menu = (By.XPATH, "//button[@id='btn-menus-callout']")

        self.select_crm = (By.XPATH, "(//span[normalize-space()='CRM'])[1]")
        self.click_e_signatures = (By.XPATH, "//a[.//div[normalize-space()='E-signatures']]")
        self.enter_search = (By.XPATH, "//input[contains(@class,'ms-SearchBox-field') and @placeholder='Search']")
        self.click_1st_ref_number = (By.XPATH, "(//a[contains(@href,'/admin/digitalsignatures') and contains(text(),'DS/')])[1]")
        self.click_document = (By.XPATH, "//button[.//span[normalize-space()='Documents']]")
        self.click_vat_return_folder = (By.XPATH, "//div[@role='gridcell']//button[@title='VAT Returns']")
        self.click_year_folder = (By.XPATH, "(//div[@role='gridcell']//button[contains(@class,'ms-Link')])[1]")
        self.click_period_folder = (By.XPATH, "(//div[@role='gridcell']//button[@title])[1]")
        self.click_first_file = (By.XPATH, "(//div[@data-automationid='DetailsRow']//button[contains(@class,'ms-Link')])[1]")
        self.click_download_file = (By.XPATH, "//div[contains(@class,'ms-Panel-navigation')]//button[@title='Download']")

        #----------------------------------changes-----------------------------------------------------------------------

        self.click_pending = (By.XPATH, "(//span[normalize-space()='Pending'])[last()]")
        self.select_e_sign_drop_down = (
            By.XPATH,"//div[contains(@class,'ms-Callout-main') and .//*[normalize-space()='E-signature status']]//div[contains(@class,'rs-control')]"
            # "//div[normalize-space()='E-signature status']/following::div[contains(@class,'rs-control')][1]"
        )

        self.send_option = (
            By.XPATH,
            "//div[contains(@class,'rs-option') and normalize-space()='Send']"
        )
        self.enter_remark_e_sign = (By.XPATH, "//label[normalize-space()='Remark']/following::textarea[1]")
        self.e_sign_submit = (By.XPATH, "(//button[@type='button' and .//span[normalize-space()='Submit']])[1]")
        self.back_button_for_verify = (By.XPATH, "//span[contains(text(),'Back')]")
        self.click_view_button = (By.XPATH,"(//i[@data-icon-name='View']/ancestor::button)[1]")
        self.click_send_button = (By.XPATH, "//span[starts-with(@id,'btn-status') and normalize-space()='Sent']")
        self.click_drop_down_status = (By.XPATH, "//div[normalize-space()='E-signature status']/following::input[starts-with(@id,'react-select')][1]")
        self.edit_icon = (By.XPATH, "(//i[@data-icon-name='Edit']/ancestor::button)[1]")






#-----------------------------------------------------------------------------------------------------------------------


    def Select_Search(self):
        try:
            client = WebDriverWait(self.driver,40).until(EC.visibility_of_element_located(self.search))
            time.sleep(.2)
            client.click()
            time.sleep(.5)
            print("Click on search field successfully.....! ")
        except Exception as e:
            print(f"Error on click:{e}")


    def Enter_Company(self, company_name="DARSAH LTD", timeout=12, os=None):

        driver = self.driver
        wait = WebDriverWait(driver, timeout)
        self.company_name = company_name

        xpaths = [
            "//div[contains(@class,'ms-SearchBox-iconContainer')]/following-sibling::input[@placeholder='Search...']",
            "//input[@id='SearchBox33' and @role='searchbox']",

        ]

        last_exc = None
        for xp in xpaths:
            try:
                el = wait.until(EC.presence_of_element_located((By.XPATH, xp)))
                wait.until(EC.visibility_of(el))

                try:
                    wait.until(EC.element_to_be_clickable((By.XPATH, xp)))
                    el.click()
                except Exception:
                    driver.execute_script("arguments[0].click();", el)

                try:
                    el.clear()
                except Exception:
                    pass
                el.send_keys(company_name)

                time.sleep(0.2)
                el.send_keys(Keys.ENTER)

                time.sleep(0.5)
                print(f"Entered '{company_name}' using XPath: {xp}")
                return True


            except Exception as e:
                last_exc = e
                continue

        try:
            path = os.path.join(os.getcwd(), "enter_company_failure.png")
            driver.save_screenshot(path)
            print("Enter_Company: FAILED — screenshot saved to", path)
        except Exception:
            pass

        print("Enter_Company: FAILED. Last exception:", repr(last_exc))
        return False



    def Click_Company(self):
        try:
            click_on_selected_company = WebDriverWait(self.driver,40).until(EC.presence_of_element_located(self.click_company))
            time.sleep(.3)
            click_on_selected_company.click()
            time.sleep(.2)
            print("Click on company successfully....!!")
        except Exception as e:
            print(f"Enter on click: {e}")
            time.sleep(.5)

#--------------------------------------------------------------------------------------------------------------------------

    def Click_Input(self):
        try:
            input = WebDriverWait(self.driver, 40).until(EC.visibility_of_element_located(self.click_input_drop_down))
            time.sleep(.2)

            input.click()
            time.sleep(.2)
            print("Input drop down open successfully....!!")
        except Exception as e:
            print(f"Error on click:{e}")


    def Vat_Return_Section(self):
        try:
            vat = WebDriverWait(self.driver, 40).until(EC.visibility_of_element_located(self.vat_return_section))
            time.sleep(.2)
            vat.click()
            time.sleep(.2)

            print("Click on  vat return section successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)



    def Click_Enable_MTD(self):
        try:
            MTD = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_enable_MTD))
            time.sleep(.2)
            MTD.click()
            time.sleep(.2)

            print("Click on Enable MTD section successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)




    def Click_Reauthorized(self):
        try:
            reauthorized = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_reauthorized))
            time.sleep(.2)
            reauthorized.click()
            time.sleep(.2)

            print("Click on Reauthorized section successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Handle_MTD_Or_Reauthorized(self):
        try:
            time.sleep(1)

            enable_mtd = self.driver.find_elements(*self.click_enable_MTD)

            if enable_mtd and enable_mtd[0].is_displayed():
                print("Enable MTD is available, so clicking Enable MTD...")
                self.Click_Enable_MTD()

            else:
                reauthorized = self.driver.find_elements(*self.click_reauthorized)

                if reauthorized and reauthorized[0].is_displayed():
                    print("Enable MTD is not available, so clicking Reauthorized...")
                    self.Click_Reauthorized()
                else:
                    print("Neither Enable MTD nor Reauthorized button is available.")

            time.sleep(0.2)

        except Exception as e:
            print(f"Error while handling MTD/Reauthorized condition: {e}")
            time.sleep(0.2)



    def Click_Continue(self):
        try:
            cont = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_continue))
            time.sleep(.2)
            cont.click()
            time.sleep(.2)

            print("Click on Continue button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)

    def Click_HMRC_Online(self):
        try:
            hmrc = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_HMRC_online))
            time.sleep(.2)
            hmrc.click()
            time.sleep(.2)

            print("Click on Sign in to the HMRC online service button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)



    def Click_Test_User_Credentials(self):
        try:
            wait = WebDriverWait(self.driver, 40)

            old_windows = self.driver.window_handles.copy()

            user = wait.until(
                EC.element_to_be_clickable(self.click_user_credentials)
            )
            time.sleep(0.5)
            user.click()

            # wait for new tab
            wait.until(lambda d: len(d.window_handles) > len(old_windows))

            # switch to newly opened tab
            new_window = [w for w in self.driver.window_handles if w not in old_windows][0]
            self.driver.switch_to.window(new_window)

            # confirm correct page loaded
            wait.until(lambda d: "api-test-user" in d.current_url)
            time.sleep(1)

            print("Clicked on user credentials and switched to new tab successfully....!!")
            print("Current URL:", self.driver.current_url)

        except Exception as e:
            print(f"Error in Click_Test_User_Credentials: {e}")
            raise


    def Scroll_Down_Page(self):
        try:
            wait = WebDriverWait(self.driver, 40)
            wait.until(lambda d: "api-test-user" in d.current_url)

            self.driver.execute_script("window.scrollBy(0, 500);")
            time.sleep(1)

            print("Page scrolled down successfully on new tab....!!")

        except Exception as e:
            print(f"Error while scrolling: {e}")
            raise


    def Click_Radio_Organization(self):
        try:
            wait = WebDriverWait(self.driver, 40)

            wait.until(lambda d: "api-test-user" in d.current_url)

            label = wait.until(
                EC.presence_of_element_located((By.XPATH, "//label[@for='Organisation']"))
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center', inline:'nearest'});",
                label
            )
            time.sleep(0.5)

            try:
                label.click()
            except Exception:
                self.driver.execute_script("arguments[0].click();", label)

            # verify selected
            radio = wait.until(
                EC.presence_of_element_located((By.ID, "Organisation"))
            )

            if not radio.is_selected():
                raise Exception("Organisation radio button was not selected.")

            print("Click on Radio button of organization successfully....!!")

        except Exception as e:
            print(f"Error on Click Radio Organization: {e}")
            raise



    def Click_Create(self):
        try:
            create = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_create))
            time.sleep(.2)
            create.click()
            time.sleep(.2)

            print("Click on create button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)

    def Get_User_ID(self):
        try:
            wait = WebDriverWait(self.driver, 30)

            user_id_element = wait.until(
                EC.presence_of_element_located(self.user_id_value)
            )

            user_id = user_id_element.text.strip()

            print(f"User ID is: {user_id}")
            return user_id

        except Exception as e:
            print(f"Error while getting User ID: {e}")
            raise

    def Get_User_Pass(self):
        try:
            wait = WebDriverWait(self.driver, 30)

            Password_id_element = wait.until(
                EC.presence_of_element_located(self.password_id_value)
            )

            Password = Password_id_element.text.strip()

            print(f"Password is: {Password}")
            return Password

        except Exception as e:
            print(f"Error while getting User Pass: {e}")
            raise

    # def Get_Vat_Registration_Date(self):
    #     try:
    #         wait = WebDriverWait(self.driver, 20)
    #
    #         Vat_Date = wait.until(
    #             EC.presence_of_element_located(self.vat_registration_date)
    #         )
    #
    #         Vat_Registration_Date = Vat_Date.text.strip()
    #
    #         print(f"Registration Date: {Vat_Registration_Date}")
    #         return Vat_Registration_Date
    #
    #     except Exception as e:
    #         print(f"Error while getting Vat Date: {e}")
    #         raise


    def Get_Vat_Registration_Date(self):
        try:
            wait = WebDriverWait(self.driver, 40)

            Vat_Date = wait.until(
                EC.presence_of_element_located(self.vat_registration_date)
            )

            raw_date = Vat_Date.text.strip()
            print(f"Raw Date: {raw_date}")

            # Try multiple formats
            for fmt in ("%d %B %Y", "%Y-%m-%d", "%d/%m/%Y"):
                try:
                    parsed_date = datetime.strptime(raw_date, fmt)
                    formatted_date = parsed_date.strftime("%d:%m:%Y")
                    print(f"Formatted Date: {formatted_date}")
                    return formatted_date
                except:
                    continue

            raise Exception(f"Unknown date format: {raw_date}")

        except Exception as e:
            print(f"Error while getting Vat Date: {e}")
            raise



    def Get_Vat_Registration(self):
        try:
            wait = WebDriverWait(self.driver, 40)

            Vat_Reg = wait.until(
                EC.presence_of_element_located(self.vat_registration_no)
            )

            Vat_Registration_No = Vat_Reg.text.strip()

            print(f"Vat Registration Number: {Vat_Registration_No}")
            return Vat_Registration_No

        except Exception as e:
            print(f"Error while getting Vat No: {e}")
            raise



    def Switch_Back_And_Enter_User_ID(self, user_id):
        try:
            wait = WebDriverWait(self.driver, 30)

            # switch to original tab
            self.driver.switch_to.window(self.parent_window)
            print("Switched back to parent/original tab successfully....!!")

            # close all extra tabs except parent
            all_tabs = self.driver.window_handles.copy()
            for tab in all_tabs:
                if tab != self.parent_window:
                    self.driver.switch_to.window(tab)
                    self.driver.close()
                    print(f"Closed extra tab: {tab}")

            # switch again to parent tab
            self.driver.switch_to.window(self.parent_window)
            wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
            time.sleep(0.5)

            # wait for user id input
            user_id_input = wait.until(
                EC.presence_of_element_located(self.user_id)
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                user_id_input
            )
            time.sleep(0.5)

            user_id_input.clear()
            user_id_input.send_keys(user_id)

            print(f"User ID entered successfully: {user_id}")

        except Exception as e:
            print(f"Error while switching back, closing tabs, and entering User ID: {e}")
            raise

    # def Switch_Back_And_Enter_User_ID(self, user_id):
    #     try:
    #         wait = WebDriverWait(self.driver, 20)
    #
    #         # switch back to original tab
    #         self.driver.switch_to.window(self.parent_window)
    #         print("Switched back to parent/original tab successfully....!!")
    #
    #         # wait for user id input on old page
    #         user_id_input = wait.until(
    #             EC.presence_of_element_located(self.user_id)
    #         )
    #
    #         self.driver.execute_script(
    #             "arguments[0].scrollIntoView({block:'center'});",
    #             user_id_input
    #         )
    #         time.sleep(0.5)
    #
    #         user_id_input.clear()
    #         user_id_input.send_keys(user_id)
    #
    #         print(f"User ID entered successfully: {user_id}")
    #
    #     except Exception as e:
    #         print(f"Error while switching back and entering User ID: {e}")
    #         raise


    def Enter_Password(self, pass_id):
        try:
            wait = WebDriverWait(self.driver, 20)

            # switch back to original tab
            # self.driver.switch_to.window(self.parent_window)
            # print("Switched back to parent/original tab successfully....!!")

            # wait for user id input on old page
            user_id_input = wait.until(
                EC.presence_of_element_located(self.pass_id)
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                user_id_input
            )
            time.sleep(0.5)

            user_id_input.clear()
            user_id_input.send_keys(pass_id)

            print(f"Password entered successfully: {pass_id}")

        except Exception as e:
            print(f"Error while switching back and entering Password ID: {e}")
            raise


    def Click_SignIn_Button(self):
        try:
            signIn = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_hmrc_submit))
            time.sleep(.2)
            signIn.click()
            time.sleep(.2)

            print("Click on signIn button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Give_Permission(self):
        try:
            permission = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.give_permission))
            time.sleep(.2)
            permission.click()
            time.sleep(.2)

            print("Click on Permission button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Store_Current_Vat_Page_URL(self):
        try:
            self.expected_vat_page_url = self.driver.current_url
            print(f"Stored VAT page URL: {self.expected_vat_page_url}")
        except Exception as e:
            print(f"Error while storing VAT page URL: {e}")
            raise


    def Verify_And_Return_To_Expected_Vat_Page(self):
        try:
            if not self.expected_vat_page_url:
                raise Exception(
                    "Expected VAT page URL is not stored. Call Store_Current_Vat_Page_URL() before redirect flow.")

            wait = WebDriverWait(self.driver, 20)
            wait.until(lambda d: d.current_url != "")

            current_url = self.driver.current_url
            print(f"Current URL after redirect: {current_url}")
            print(f"Expected URL: {self.expected_vat_page_url}")

            if current_url != self.expected_vat_page_url:
                print("Redirected to unexpected URL. Navigating back to expected VAT page...")
                self.driver.get(self.expected_vat_page_url)
                wait.until(lambda d: d.current_url == self.expected_vat_page_url)

            print("Returned to expected VAT page successfully....!!")

        except Exception as e:
            print(f"Error while verifying/navigating to expected VAT page: {e}")
            raise

    # def Verify_And_Return_To_Expected_Vat_Page(self):
    #     try:
    #         wait = WebDriverWait(self.driver, 20)
    #         wait.until(lambda d: d.current_url != "")
    #
    #         current_url = self.driver.current_url
    #         print(f"Current URL after redirect: {current_url}")
    #         print(f"Expected URL: {self.expected_vat_page_url}")
    #
    #         if current_url != self.expected_vat_page_url:
    #             print("Redirected to unexpected URL. Navigating back to expected VAT page...")
    #             self.driver.get(self.expected_vat_page_url)
    #             wait.until(lambda d: d.current_url == self.expected_vat_page_url)
    #
    #         print("Returned to expected VAT page successfully....!!")
    #
    #     except Exception as e:
    #         print(f"Error while verifying/navigating to expected VAT page: {e}")
    #         raise




    def Click_Edit(self):
        try:
            edit = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_edit))
            time.sleep(.2)
            edit.click()
            time.sleep(.2)

            print("Click on edit button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)

    def Enter_Vat_Registration_Date(self, formatted_date):
        try:
            wait = WebDriverWait(self.driver, 40)

            input_date = formatted_date.replace(":", "/")

            date_input = wait.until(
                EC.presence_of_element_located(self.vat_registration_date_input)
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                date_input
            )

            time.sleep(0.5)

            self.driver.execute_script("""
                arguments[0].value = arguments[1];

                arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
                arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
                arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));
            """, date_input, input_date)

            print(f"VAT Registration Date entered successfully: {input_date}")

        except Exception as e:
            print(f"Error while entering VAT Registration Date: {e}")
            self.driver.save_screenshot("vat_registration_date_error.png")
            raise


    # def Enter_Vat_Registration_Date(self, formatted_date):
    #     try:
    #         wait = WebDriverWait(self.driver, 40)
    #
    #         # convert 13:04:2017 -> 13/04/2017
    #         input_date = formatted_date.replace(":", "/")
    #
    #         date_input = wait.until(
    #             EC.presence_of_element_located(self.vat_registration_date_input)
    #         )
    #
    #         self.driver.execute_script(
    #             "arguments[0].scrollIntoView({block:'center'});",
    #             date_input
    #         )
    #         time.sleep(0.5)
    #
    #         # click field
    #         date_input.click()
    #         time.sleep(0.2)
    #
    #         # clear existing value properly
    #         date_input.send_keys(Keys.CONTROL, "a")
    #         time.sleep(0.2)
    #         date_input.send_keys(Keys.BACKSPACE)
    #         time.sleep(0.2)
    #
    #         # fallback clear using JS also
    #         self.driver.execute_script("arguments[0].value = '';", date_input)
    #         time.sleep(0.2)
    #
    #         # enter new value
    #         date_input.send_keys(input_date)
    #         time.sleep(0.5)
    #
    #         print(f"VAT Registration Date entered successfully: {input_date}")
    #
    #     except Exception as e:
    #         print(f"Error while entering VAT Registration Date: {e}")
    #         raise



    def Enter_Vat_No(self, formatted_date):
        try:
            wait = WebDriverWait(self.driver, 40)

            # convert 13:04:2017 -> 13/04/2017
            input_date = formatted_date.replace(":", "/")

            date_input = wait.until(
                EC.presence_of_element_located(self.vat_registration_date_input)
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                date_input
            )
            time.sleep(0.5)

            # click field
            date_input.click()
            time.sleep(0.2)

            # clear existing value properly
            date_input.send_keys(Keys.CONTROL, "a")
            time.sleep(0.2)
            date_input.send_keys(Keys.BACKSPACE)
            time.sleep(0.2)

            # fallback clear using JS also
            self.driver.execute_script("arguments[0].value = '';", date_input)
            time.sleep(0.2)

            # enter new value
            date_input.send_keys(input_date)
            time.sleep(0.5)

            print(f"VAT Registration Date entered successfully: {input_date}")

        except Exception as e:
            print(f"Error while entering VAT Registration Date: {e}")
            raise



    def Enter_Vat_Registration_Number(self, vat_number):
        try:
            wait = WebDriverWait(self.driver, 40)

            vat_input = wait.until(
                EC.presence_of_element_located(self.enter_vat)
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                vat_input
            )
            time.sleep(0.5)

            # click field first
            vat_input.click()
            time.sleep(0.2)

            # clear old value
            vat_input.send_keys(Keys.CONTROL, "a")
            time.sleep(0.2)
            vat_input.send_keys(Keys.DELETE)
            time.sleep(0.2)

            # extra fallback clear
            self.driver.execute_script("arguments[0].value = '';", vat_input)
            time.sleep(0.2)

            # enter new VAT registration number
            vat_input.send_keys(str(vat_number))
            time.sleep(0.5)

            entered_value = vat_input.get_attribute("value")
            print(f"VAT Registration Number entered successfully: {entered_value}")

        except Exception as e:
            print(f"Error while entering VAT Registration Number: {e}")
            raise

    def Click_Save(self):
        try:
            save = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.save))
            time.sleep(.2)
            save.click()
            time.sleep(.2)

            print("Click on save button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)






#--------------------edit vat functionality -----------------------------------------------------------------------------


    def Click_VAT_return(self):
        try:
            vat_return = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.vat_return))
            time.sleep(.2)
            vat_return.click()
            time.sleep(.2)

            print("Click on Vat return button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)





    def Click_Add_Vat(self):
        try:
            vat = WebDriverWait(self.driver, 40).until(EC.visibility_of_element_located(self.add_vate))
            time.sleep(.2)
            vat.click()
            time.sleep(.2)

            print("Click on  vat return section successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)



    def Select_Obligations(self):
        driver = self.driver
        wait = WebDriverWait(driver, 40)

        try:
            # Wait until element is clickable
            obligation = wait.until(
                EC.element_to_be_clickable(self.obligations)
            )
            time.sleep(0.2)

            # Scroll to center
            driver.execute_script("arguments[0].scrollIntoView({block:'center'});", obligation)
            time.sleep(0.2)

            # Try normal click
            try:
                obligation.click()
            except:
                # JS click fallback
                driver.execute_script("arguments[0].click();", obligation)

            time.sleep(0.3)

            # Press ENTER
            active = driver.switch_to.active_element
            active.send_keys(Keys.ENTER)
            time.sleep(0.2)

            print("Select Obligation successfully...!!")

        except Exception as e:
            print(f"Error on Click: {e}")
            time.sleep(0.2)



    def Save_Vat(self):

        try:
            save_vat = WebDriverWait(self.driver, 40).until(EC.visibility_of_element_located(self.save_vat))
            time.sleep(.2)
            save_vat.click()
            time.sleep(.2)

            # update_message = WebDriverWait(self.driver, 10).until(
            #     EC.visibility_of_element_located(
            #         (By.XPATH, "//*[contains(normalize-space(), 'Dividends created successfully')]"))
            # )
            #
            # # Assert the presence of the success message
            # assert update_message, "Dividends created successfully"
            #
            print("Test Case 20 - Pass: Vat saved successfully.")

        except Exception as e:
            print(f"Error: {e}")

            time.sleep(2)


    def Edit_Vat_Return(self):
        try:
            edit_vat = WebDriverWait(self.driver, 40).until(EC.visibility_of_element_located(self.edit_vat_return))
            time.sleep(.2)
            edit_vat.click()
            time.sleep(.2)

            print("Click on edit vat return section successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Click_Import(self):
        try:
            wait = WebDriverWait(self.driver, 40)

            import_file = wait.until(
                EC.element_to_be_clickable(self.click_import)
            )
            import_file.click()
            time.sleep(2)

            pyautogui.write(r"C:\Users\CT_USER\Desktop\test\Sample.CSV.xlsx")
            time.sleep(2)
            pyautogui.press("enter")
            time.sleep(2)

            print("Import VAT return file uploaded successfully....!!")

        except Exception as e:
            print(f"Error on Import Click/File Upload: {e}")
            raise

    # def Click_Import(self):
    #     try:
    #         wait = WebDriverWait(self.driver, 30)
    #
    #         file_path = r "C:\Users\CT_USER\Desktop\test\Sample.CSV.xlsx"
    #
    #         if not os.path.exists(file_path):
    #             raise Exception(f"File not found: {file_path}")
    #
    #         import_file = wait.until(
    #             EC.element_to_be_clickable(self.click_import)
    #         )
    #
    #         import_file.click()
    #         time.sleep(1)
    #
    #         file_input = wait.until(
    #             EC.presence_of_element_located(
    #                 (By.XPATH, "//input[@type='file']")
    #             )
    #         )
    #
    #         self.driver.execute_script("""
    #             arguments[0].style.display = 'block';
    #             arguments[0].style.visibility = 'visible';
    #             arguments[0].style.opacity = 1;
    #         """, file_input)
    #
    #         file_input.send_keys(file_path)
    #
    #         print("Import VAT return file uploaded successfully....!!")
    #
    #     except Exception as e:
    #         print(f"Error on Import Click/File Upload: {type(e).__name__} - {e}")
    #         self.driver.save_screenshot("vat_import_error.png")
    #         raise
    #
    def wait_for_blockers_to_disappear(self, timeout=40):
        blockers = [
            (By.XPATH, "//*[contains(@class,'spinner')]"),
            (By.XPATH, "//*[contains(@class,'Spinner')]"),
            (By.XPATH, "//*[contains(@class,'loading')]"),
            (By.XPATH, "//*[contains(@class,'Loading')]"),
            (By.XPATH, "//div[contains(@class,'ms-Overlay')]"),
        ]

        for blocker in blockers:
            try:
                WebDriverWait(self.driver, timeout).until(
                    EC.invisibility_of_element_located(blocker)
                )
            except TimeoutException:
                pass



    # def Send_Button(self):
    #     # try:
    #         send = WebDriverWait(self.driver, 20).until(EC.visibility_of_element_located(self.click_send))
    #         time.sleep(.2)
    #         send.click()
    #         time.sleep(.2)
    #
    #         print("Click on Send button successfully....!!")
    #     # except Exception as e:
    #     #     print(f"Error on Click:{e}")
    #         time.sleep(.2)

    def Send_Button(self):
        try:
            wait = WebDriverWait(self.driver, 30)

            # Wait until spinner disappears
            wait.until(
                EC.invisibility_of_element_located(
                    (By.XPATH, "//*[contains(@class,'spinner')]")
                )
            )

            send = wait.until(
                EC.element_to_be_clickable(self.click_send)
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                send
            )

            try:
                send.click()
            except:
                self.driver.execute_script("arguments[0].click();", send)

            print("Click on Send button successfully....!!")

        except Exception as e:
            print(f"Error on Send Button: {e}")
            raise



    def Enter_Reviewer(self):
        try:

            review = WebDriverWait(self.driver, 30).until(
                EC.visibility_of_element_located(self.enter_reviewer)
            )
            time.sleep(0.2)

            review.send_keys('gaurav.modi@actingoffice.co.uk')
            time.sleep(0.5)

            review.send_keys(Keys.ENTER)
            time.sleep(0.5)

            print("Reviewer selected successfully....!!")

        except Exception as e:
            print(f"Error on Enter Reviewer: {e}")
            raise


    def Enter_Remarks(self, remarks):
        try:
            wait = WebDriverWait(self.driver, 30)

            iframe = wait.until(
                EC.presence_of_element_located((By.XPATH, "//iframe[contains(@class,'cke_wysiwyg_frame')]"))
            )
            time.sleep(.2)
            self.driver.switch_to.frame(iframe)
            time.sleep(.2)

            body = wait.until(
                EC.presence_of_element_located((By.XPATH, "//body"))
            )
            time.sleep(.2)
            body.click()
            time.sleep(.2)
            body.send_keys(Keys.CONTROL, "a")
            body.send_keys(Keys.DELETE)
            time.sleep(.2)
            body.send_keys(remarks)
            time.sleep(.2)

            print("Remarks entered successfully....!!")

        except Exception as e:
            print(f"Error while entering remarks: {e}")
            raise

        finally:
            self.driver.switch_to.default_content()



    def Add_Attachment(self):
        try:
            wait = WebDriverWait(self.driver, 30)

            import_file = wait.until(
                EC.element_to_be_clickable(self.add_attachment)
            )
            import_file.click()
            time.sleep(2)

            form_device_attachment = wait.until(EC.presence_of_element_located(self.select_form_device))
            form_device_attachment.click()
            time.sleep(2)

            pyautogui.write(r"C:\Users\CT_USER\Desktop\test\Sample.CSV.xlsx")
            time.sleep(1)
            pyautogui.press("enter")

            print("Attachment file added successfully....!!")

        except Exception as e:
            print(f"Error on Import Click/File Upload: {e}")
            raise


    def Save_Request(self):
        try:
            request = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.save_request))
            time.sleep(.2)
            request.click()
            time.sleep(.2)

            print("Click on save request successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Click_Review(self):
        try:
            review = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.click_review))
            time.sleep(.2)
            review.click()
            time.sleep(.2)

            print("Click on Review request successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


#---------------------------------------------------------------------------------------------------------------------------------------------------------------


    def Click_Download_working(self):
        try:
            download = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.click_download_workings))
            time.sleep(.2)
            download.click()
            time.sleep(.2)

            print("Click on download working button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Click_Reject_Button(self):
        try:
            reject = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.click_reject_button))
            time.sleep(.2)
            reject.click()
            time.sleep(.2)

            print("Click on Reject  button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Click_Reason_Drop_Down(self):
        try:
            wait = WebDriverWait(self.driver, 30)

            reason_input = wait.until(
                EC.presence_of_element_located(
                    (By.XPATH, "//input[contains(@id,'react-select')]")
                )
            )

            # scroll + JS click (fix interactable issue)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", reason_input)
            self.driver.execute_script("arguments[0].click();", reason_input)

            time.sleep(0.3)

            # select option
            reason_input.send_keys("Change")
            reason_input.send_keys(Keys.ENTER)

            print("Reason selected successfully")

        except Exception as e:
            print(f"Error on Reason dropdown: {e}")



    def Enter_Remark_Text(self, text="only for testing"):
        try:
            wait = WebDriverWait(self.driver, 30)

            # wait editor container first
            wait.until(EC.presence_of_element_located(
                (By.XPATH, "//div[contains(@class,'editor')]")
            ))

            # get iframe dynamically
            iframe = wait.until(EC.presence_of_element_located(
                (By.XPATH, "//iframe[contains(@class,'cke_wysiwyg_frame')]")
            ))

            # switch using JS (more stable)
            self.driver.switch_to.frame(iframe)

            body = wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

            body.click()
            body.clear()
            body.send_keys(text)
            time.sleep(.2)

            print(f"Remark entered: {text}")

            self.driver.switch_to.default_content()

        except Exception as e:
            self.driver.switch_to.default_content()
            print(f"Error in remark: {e}")
            raise





    def Click_Reject_Reason(self):
        try:
            reason = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.reject_reason))
            time.sleep(.2)
            reason.click()
            time.sleep(.2)

            print("Click on Reject  reason button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Click_Send_Again(self):
        try:
            send_again = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_send_again))
            time.sleep(.2)
            send_again.click()
            time.sleep(.2)

            print("Click on send again button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)



    # def Click_Review_Button(self):
    #     try:
    #         review_btn = WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.click_review_button))
    #         time.sleep(.2)
    #         review_btn .click()
    #         time.sleep(.2)
    #
    #         print("Click on send again button successfully....!!")
    #     except Exception as e:
    #         print(f"Error on Click:{e}")
    #         time.sleep(.2)

#------------------------------------------------------------------------------------------------------------------------


    def Click_Next(self):
        try:
            next = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.click_next))
            time.sleep(.2)
            next.click()
            time.sleep(.2)

            print("Click on Next button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)



    def Click_Approve(self):
        try:
            approve = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.click_approve))
            time.sleep(.2)
            approve.click()
            time.sleep(.2)

            print("Click on approve button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)



    def Click_Yes(self):
        try:
            yes = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.click_yes))
            time.sleep(.2)
            yes.click()
            time.sleep(.2)

            print("Click on Yes button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def E_Sign(self):
        try:
            sign = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.e_sign))
            time.sleep(.2)
            sign .click()
            time.sleep(.2)

            print("Click on E-Sign button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)

    def wait_for_loader_to_disappear(self, timeout=60):
        try:
            wait = WebDriverWait(self.driver, timeout)

            loader_xpath = (
                "//*[contains(@class,'spinner') "
                "or contains(@class,'loader') "
                "or contains(@class,'loading') "
                "or contains(@class,'ms-Spinner') "
                "or contains(@class,'ms-Overlay') "
                "or contains(@aria-label,'Loading') "
                "or contains(text(),'Loading')]"
            )

            wait.until(EC.invisibility_of_element_located((By.XPATH, loader_xpath)))

            print("Loader disappeared successfully.....!!")

        except TimeoutException:
            print("Loader still visible or not found within timeout, continuing...")


#----------------------------------changes------------------------------------------------------------------------------

    def Click_Pending(self):
        try:
            wait = WebDriverWait(self.driver, 90)

            # wait after E-Sign because card is async generated
            time.sleep(5)

            # scroll bottom/right side where e-signature card appears
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)

            # Debug body text
            print("Pending in page text:", "Pending" in self.driver.execute_script("return document.body.innerText"))

            # wait until Pending text appears anywhere
            wait.until(lambda d: "Pending" in d.execute_script("return document.body.innerText"))

            pending_elements = self.driver.find_elements(
                By.XPATH,
                "//*[contains(normalize-space(.),'Pending')]"
            )

            visible_pending = [el for el in pending_elements if el.is_displayed()]

            print("Pending elements:", len(pending_elements))
            print("Visible pending:", len(visible_pending))

            if not visible_pending:
                raise Exception("Pending text found in page, but no visible Pending element")

            pending = visible_pending[-1]

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center', inline:'center'});",
                pending
            )
            time.sleep(0.5)

            self.driver.execute_script("arguments[0].click();", pending)

            print("Clicked Pending successfully.....!!")

        except Exception as e:
            print(f"Error on Click_Pending: {type(e).__name__} - {e}")
            raise



    def Select_Drop_Down(self, option_text=None):
        try:
            wait = WebDriverWait(self.driver, 30)

            dropdown = wait.until(EC.presence_of_element_located((
                By.XPATH,
                "//div[contains(@class,'ms-Callout-main') or contains(@class,'ms-Modal')]"
                "//div[contains(@class,'rs-control')]"
            )))

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center', inline:'center'});",
                dropdown
            )

            time.sleep(0.5)

            self.driver.execute_script("arguments[0].click();", dropdown)
            time.sleep(0.5)

            input_box = wait.until(EC.presence_of_element_located((
                By.XPATH,
                "//div[contains(@class,'ms-Callout-main') or contains(@class,'ms-Modal')]"
                "//input[contains(@id,'react-select')]"
            )))

            self.driver.execute_script("arguments[0].focus();", input_box)

            if option_text:
                input_box.send_keys(option_text)
                time.sleep(0.5)
                input_box.send_keys(Keys.ENTER)
            else:
                input_box.send_keys(Keys.ARROW_DOWN)
                time.sleep(0.5)
                input_box.send_keys(Keys.ENTER)

            time.sleep(0.5)

            print("Selected dropdown option successfully.....!!")

        except Exception as e:
            print(f"Error on Select_Drop_Down: {type(e).__name__} - {e}")
            raise



    def Enter_Remark(self):
        try:
            e_sign_remark = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.enter_remark_e_sign))
            time.sleep(.2)
            e_sign_remark.send_keys("Only for testing....!!")
            time.sleep(.2)

            print("Enter Remark successfully.....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)

    def Submit(self):
        try:
            click_submit = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.e_sign_submit))
            time.sleep(.2)
            click_submit.click()
            time.sleep(.2)

            print("Click on Submit button for  e Sign successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Back_Button_For_Verify(self):
        try:
            wait = WebDriverWait(self.driver, 30)

            back_button = wait.until(
                EC.presence_of_element_located(self.back_button_for_verify)
            )

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                back_button
            )
            time.sleep(0.3)

            try:
                wait.until(EC.element_to_be_clickable(self.back_button_for_verify))
                back_button.click()
            except ElementClickInterceptedException:
                self.driver.execute_script("arguments[0].click();", back_button)

            print("Click on Back button successfully....!!")

        except Exception as e:
            print(f"Error on Back button click: {e}")
            raise


    def Click_View_Button(self):
        try:
            view_button = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.click_view_button))
            time.sleep(.2)
            view_button.click()
            time.sleep(.2)

            print("Click on view button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)

    def Click_Send_Button(self):
        try:
            send_button = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.click_send_button))
            time.sleep(.2)
            send_button.click()
            time.sleep(.2)

            print("Click on send button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)

    def Click_Drop_Down_Status(self):
        try:
            wait = WebDriverWait(self.driver, 30)

            dropdown = wait.until(EC.element_to_be_clickable(self.click_drop_down_status))
            dropdown.click()
            time.sleep(.2)


            # use active element (real input of react-select)
            active = self.driver.switch_to.active_element
            # active.send_keys(Keys.ARROW_DOWN)
            time.sleep(0.3)
            active.send_keys(Keys.ENTER)

            print("Selected Send option successfully....!!")

        except Exception as e:
            print(f"Error on Select_Drop_Down: {e}")
            raise



    def Click_First_Edit_Button(self):
        try:
            edit_btn = WebDriverWait(self.driver, 40).until(
                EC.element_to_be_clickable(self.edit_icon)
            )

            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", edit_btn)
            self.driver.execute_script("arguments[0].click();", edit_btn)

            print("Clicked on first Edit button successfully....!!")

        except Exception as e:
            print(f"Error on Edit button click: {e}")
            raise

    def Click_email_options(self):
        try:
            wait = WebDriverWait(self.driver, 30)

            # Step 1: Wait for E-Signature notification
            wait.until(
                EC.visibility_of_element_located(
                    (
                        By.XPATH,
                        "//*[@role='region' and contains(., 'E-Signature')]"
                    )
                )
            )

            print("E-Signature notification displayed successfully.")

            # Step 2: Locate Send Options button
            email_options = wait.until(
                EC.element_to_be_clickable(self.send_option_email)
            )

            # Step 3: Click immediately
            email_options.click()

            print("Email options dropdown clicked successfully.")

        except TimeoutException:
            print("Timeout: Send Options button was not found or clickable.")
            print("Current URL:", self.driver.current_url)

            buttons = self.driver.find_elements(
                By.XPATH,
                "//button[@title='Send options']"
            )

            print("Send Options buttons found:", len(buttons))

            self.driver.save_screenshot("send_options_error.png")
            raise

        except Exception as e:
            print(f"Error clicking Email Options dropdown: {e}")
            raise















    def Send_mail(self):
        try:
            mail = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.send_mail))
            time.sleep(.2)
            mail .click()
            time.sleep(.2)

            print("Click on send mail button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Click_for_mail_Send(self):
        try:
            send = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.send))
            time.sleep(.2)
            send.click()
            time.sleep(.2)

            print("Click on send button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Mail_Form(self):
        try:
            wait = WebDriverWait(self.driver, 20)


            mail = wait.until(EC.presence_of_element_located(self.from_mail))
            time.sleep(0.2)
            self.driver.execute_script("arguments[0].click();", mail)
            time.sleep(0.5)

            mail_input = wait.until(EC.visibility_of_element_located(self.from_mail_input))
            mail_input.send_keys("no-reply")
            time.sleep(0.5)
            mail_input.send_keys(Keys.ENTER)
            time.sleep(0.2)

            print("Change mail from successfully....!!")

        except Exception as e:
            print(f"Error on Click:{e}")
            raise

    def Recipient(self):
            try:
                rec = WebDriverWait(self.driver, 40).until(EC.presence_of_element_located(self.recipient))
                time.sleep(.2)
                rec.send_keys('kritika.v.nandlal@accenture.com')
                time.sleep(.2)
                rec.send_keys(Keys.ENTER)
                time.sleep(0.5)

                print("Enter on Recipient Mail id  successfully....!!")
            except Exception as e:
                print(f"Error on Click:{e}")
                time.sleep(.2)


    def Click_Mail_Icon(self):
        try:
            icon = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_mail_icon))
            time.sleep(.2)
            icon.click()
            time.sleep(.2)

            print("Click on mail icon successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)



    # def Click_Review_Mail_New_Tab(self):
    #     try:
    #         wait = WebDriverWait(self.driver, 30)
    #         old_tabs = self.driver.window_handles.copy()
    #
    #         # switch to iframe first
    #         wait.until(EC.frame_to_be_available_and_switch_to_it(self.review_iframe))
    #         time.sleep(0.5)
    #
    #         actions = ActionChains(self.driver)
    #
    #
    #         actions.key_down(Keys.CONTROL).perform()
    #         time.sleep(0.5)
    #
    #         # now find review button/link
    #         review = wait.until(
    #             EC.visibility_of_element_located(self.review_mail)
    #         )
    #
    #         # scroll to element
    #         self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", review)
    #         time.sleep(0.5)
    #
    #         # CTRL + click
    #         actions = ActionChains(self.driver)
    #         actions.key_down(Keys.CONTROL)
    #         actions.move_to_element(review)
    #         actions.click(review)
    #         actions.key_up(Keys.CONTROL)
    #         actions.perform()
    #
    #         # back to main content
    #         self.driver.switch_to.default_content()
    #
    #         # wait for new tab
    #         wait.until(lambda d: len(d.window_handles) > len(old_tabs))
    #         self.driver.switch_to.window(self.driver.window_handles[-1])
    #         time.sleep(1)
    #
    #         print("Review mail link opened successfully in new tab....!!")
    #         print("Current URL:", self.driver.current_url)
    #
    #     except Exception as e:
    #         try:
    #             ActionChains(self.driver).key_up(Keys.CONTROL).perform()
    #         except:
    #             pass
    #         self.driver.switch_to.default_content()
    #         print(f"Error on CTRL+Click Review mail: {e}")
    #         raise

    def Click_Review_Mail_New_Tab(self):
        driver = self.driver
        wait = WebDriverWait(driver, 40)

        original_window = driver.current_window_handle
        old_windows = set(driver.window_handles)

        try:
            # Always start from main document
            driver.switch_to.default_content()

            # Switch to iframe
            wait.until(
                EC.frame_to_be_available_and_switch_to_it(
                    self.review_iframe
                )
            )

            # Locate the review link/button
            review = wait.until(
                EC.presence_of_element_located(
                    self.review_mail
                )
            )

            driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                review
            )

            time.sleep(0.3)

            # Try to get URL from href
            review_url = review.get_attribute("href")

            if review_url and review_url.strip():
                # Most reliable approach for parallel execution
                driver.execute_script(
                    "window.open(arguments[0], '_blank');",
                    review_url
                )

            else:
                # If it is a button without href, click it normally
                try:
                    review.click()
                except (StaleElementReferenceException, Exception):
                    review = wait.until(
                        EC.presence_of_element_located(
                            self.review_mail
                        )
                    )
                    driver.execute_script(
                        "arguments[0].click();",
                        review
                    )

            # Return to main document
            driver.switch_to.default_content()

            # Wait for either a new tab or same-tab navigation
            try:
                wait.until(
                    lambda d: (
                            len(set(d.window_handles) - old_windows) > 0
                            or d.current_window_handle != original_window
                    )
                )
            except TimeoutException:
                # Check whether the click navigated in the same tab
                if driver.current_window_handle == original_window:
                    driver.save_screenshot(
                        "review_mail_no_new_tab.png"
                    )
                    raise TimeoutException(
                        "Review Mail action completed, but no new tab was detected."
                    )

            # Identify only the newly created window
            new_windows = set(driver.window_handles) - old_windows

            if new_windows:
                new_window = new_windows.pop()
                driver.switch_to.window(new_window)

                wait.until(
                    lambda d: d.execute_script(
                        "return document.readyState"
                    ) in ("interactive", "complete")
                )

                print(
                    "Review mail opened successfully in a new tab."
                )
                print("Current URL:", driver.current_url)

            else:
                print(
                    "Review mail opened in the current tab."
                )
                print("Current URL:", driver.current_url)

        except Exception as e:
            driver.save_screenshot(
                "review_mail_open_error.png"
            )
            print(
                f"Error while opening Review Mail: {e}"
            )
            raise

        finally:
            try:
                driver.switch_to.default_content()
            except Exception:
                pass


    def Click_Get_OTP(self):
        try:
            otp = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_get_otp))
            time.sleep(.2)
            otp.click()
            time.sleep(.2)

            print("Click on Get OTP successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Enter_OTP(self):
        try:
            wait = WebDriverWait(self.driver, 40)

            otp_inputs = wait.until(
                EC.visibility_of_all_elements_located(self.otp_boxes)
            )

            otp = "969696"

            if len(otp) != len(otp_inputs):
                raise Exception(f"OTP length mismatch. Expected {len(otp_inputs)} digits but got {len(otp)} digits.")

            for i in range(len(otp)):
                otp_inputs[i].click()
                otp_inputs[i].clear()
                otp_inputs[i].send_keys(otp[i])
                time.sleep(0.2)

            print("OTP entered successfully....!!")

        except Exception as e:
            print(f"Error while entering OTP: {e}")
            raise


    def Proceed_Securely(self):
        try:
            proceed = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.proceed_securely))
            time.sleep(.2)
            proceed.click()
            time.sleep(.2)

            print("Click on proceed securely successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Click_Accept(self):
        try:
            accept = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_accept))
            time.sleep(.2)
            accept.click()
            time.sleep(.2)

            print("Click on Accept button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Enter_Name_Signature(self):
        try:
            sign = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.enter_name_signature))
            time.sleep(.2)
            sign.send_keys('Testing')
            time.sleep(.2)

            print("Enter Name for signature successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Click_Sing_Button(self):
        try:
            sign_btn = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_sing_button))
            time.sleep(.2)
            sign_btn.click()
            time.sleep(.2)

            print("Click on Sign Button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)



    def Click_Okay_And_Return_To_Previous_Tab(self):
        try:
            wait = WebDriverWait(self.driver, 30)

            # current + previous tabs
            tabs_before_close = self.driver.window_handles.copy()
            current_tab = self.driver.current_window_handle

            previous_tabs = [tab for tab in tabs_before_close if tab != current_tab]
            if not previous_tabs:
                raise Exception("No previous tab found.")

            previous_tab = previous_tabs[-1]

            # click Okay
            okay = wait.until(
                EC.presence_of_element_located(self.click_okay)
            )
            self.driver.execute_script("arguments[0].click();", okay)
            time.sleep(1)

            print("Click on Okay button successfully....!!")

            # close current tab
            self.driver.close()
            time.sleep(1)

            # switch to previous tab
            self.driver.switch_to.window(previous_tab)
            wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
            time.sleep(1)

            print("Switched back to previous tab successfully....!!")

            # locate cross button
            cross = wait.until(
                EC.presence_of_element_located(self.close_cross)
            )

            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", cross)
            time.sleep(0.5)

            try:
                cross.click()
            except Exception:
                self.driver.execute_script("arguments[0].click();", cross)

            time.sleep(0.5)
            print("Clicked on cross button successfully....!!")

        except Exception as e:
            print(f"Error in Click_Okay_And_Return_To_Previous_Tab: {e}")
            raise


    def Three_dot(self):
        try:
            dot = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_three_dot))
            time.sleep(.2)
            dot.click()
            time.sleep(.2)

            print("Click on three dot Button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Click_Download_Report(self):
        try:
            report = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.ero_of_download_report))
            time.sleep(.2)
            report.click()
            time.sleep(.2)

            print("Click on Download report successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Submit_VAT_Return(self):
        try:
            submit_vat = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_vat_return_submit))
            time.sleep(.2)
            submit_vat.click()
            time.sleep(.2)

            print("Click on Submit VAT return Button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Click_Download(self):
        try:
            download = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_download))
            time.sleep(.2)
            download.click()
            time.sleep(.2)

            print("Click on Download icon  Button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Refresh_Page(self):
        try:
            self.driver.refresh()
            WebDriverWait(self.driver, 40).until(
                lambda d: d.execute_script("return document.readyState") == "complete"
            )
            time.sleep(1)
            print("Page refreshed successfully....!!")

        except Exception as e:
            print(f"Error while refreshing page: {e}")
            raise


    def Click_Submit(self):
        try:
            submit = WebDriverWait(self.driver,40).until(EC.element_to_be_clickable(self.click_submit))
            time.sleep(.2)
            submit.click()
            time.sleep(.2)

            print("Click on Submit Button successfully....!!")

        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Send_Mail_Again_Button(self):
        try:
            mail_again = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.send_mail_again))
            time.sleep(.2)
            mail_again.click()
            time.sleep(.2)

            print("Click on Send Mail Again Button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Download_Response(self):
        try:
            response = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.download_response))
            time.sleep(.2)
            response.click()
            time.sleep(.2)

            print("Click  response downloaded  successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Click_Cancel_Vat_Submission_Pop_up(self):
        try:
            response = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_cross_vat_submission_pop_up))
            time.sleep(.2)
            response.click()
            time.sleep(.2)

            print("Click  cancel button of Vat submission successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)

    # def Click_Cancel_Vat_Submission_Pop_up(self):
    #     try:
    #         wait = WebDriverWait(self.driver, 40)
    #
    #         self.wait_for_blockers_to_disappear()
    #
    #         close_btn = wait.until(
    #             EC.presence_of_element_located(self.click_cross_vat_submission_pop_up)
    #         )
    #
    #         self.driver.execute_script(
    #             "arguments[0].scrollIntoView({block:'center', inline:'center'});",
    #             close_btn
    #         )
    #
    #         time.sleep(0.5)
    #
    #         self.wait_for_blockers_to_disappear()
    #
    #         close_btn = wait.until(
    #             EC.element_to_be_clickable(self.click_cross_vat_submission_pop_up)
    #         )
    #
    #         try:
    #             close_btn.click()
    #         except ElementClickInterceptedException:
    #             print("Normal click intercepted, using JS click")
    #             self.wait_for_blockers_to_disappear()
    #             close_btn = wait.until(
    #                 EC.presence_of_element_located(self.click_cross_vat_submission_pop_up)
    #             )
    #             self.driver.execute_script("arguments[0].click();", close_btn)
    #
    #         print("Click cancel button of VAT submission successfully....!!")
    #
    #     except Exception as e:
    #         print(f"Error on Click_Cancel_Vat_Submission_Pop_up: {type(e).__name__} - {e}")
    #         self.driver.save_screenshot("cancel_vat_submission_popup_error.png")
    #         raise


    def Click_Back_Button(self):
        try:
            back_button = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_back_button))
            time.sleep(.2)
            back_button.click()
            time.sleep(.2)

            print("Click  on back button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def wait_for_spinner_to_disappear(self):
        wait = WebDriverWait(self.driver, 40)
        try:
            wait.until(
                EC.invisibility_of_element_located(
                    (By.XPATH, "//div[contains(@class,'spinner')]")
                )
            )
        except TimeoutException:
            print("Spinner still visible or not found, continuing...")



    def Click_mail_icon_after_submit(self):
        try:
            wait = WebDriverWait(self.driver, 40)

            # 1. Wait until loader/spinner disappears
            self.wait_for_spinner_to_disappear()

            # 2. Wait for mail button clickable
            mail_button = wait.until(
                EC.element_to_be_clickable(self.click_mail_icon_after_submit)
            )

            # 3. Scroll into view
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});", mail_button
            )

            # 4. Wait again after scroll
            self.wait_for_spinner_to_disappear()

            # 5. Click
            try:
                mail_button.click()
            except Exception:
                self.driver.execute_script("arguments[0].click();", mail_button)

            print("Clicked on first Mail icon button successfully.")

        except Exception as e:
            print(f"Error on Click Mail icon: {e}")
            raise



    #-----------------------------------------Go-to_CRM---------------------------------------------------------------------



    def Click_On_Menu(self):
        try:
            WebDriverWait(self.driver, 40).until(
                EC.invisibility_of_element_located((By.CLASS_NAME, "ant-spin-spinning"))
            )

            click_menu = WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located(self.click_on_menu)
            )
            click_menu.click()
            time.sleep(.2)
            print("Test case - 2: Pass: Click an active employee section successfully.....!")
            time.sleep(.2)

        except Exception as e:
            print(f" Error on click: {e}")


    def Select_CRM(self):
        try:
            crm = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.select_crm))
            time.sleep(.2)
            crm.click()
            time.sleep(.2)

            print("Click  on CRM Section button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Select_E_Signature(self):
        try:
            e_sign = WebDriverWait(self.driver, 40).until(EC.element_to_be_clickable(self.click_e_signatures))
            time.sleep(.2)
            e_sign.click()
            time.sleep(.2)

            print("Click  on E- Signature button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Enter_in_Search(self):
        try:
            if not self.company_name:
                raise Exception("Company name is not set. Please call Enter_Company() first.")

            e_search = WebDriverWait(self.driver, 30).until(
                EC.element_to_be_clickable(self.enter_search)
            )
            time.sleep(0.2)

            e_search.clear()
            e_search.send_keys(self.company_name)
            time.sleep(0.5)
            e_search.send_keys(Keys.ENTER)

            print(f"Search entered successfully with company name: {self.company_name}")

        except Exception as e:
            print(f"Error on search: {e}")
            time.sleep(0.2)


    def Click_1st_Ref(self):

            try:
                ref = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.click_1st_ref_number))
                time.sleep(.2)
                ref.click()
                time.sleep(.2)

                print("Click  on 1st ref successfully....!!")
            except Exception as e:
                print(f"Error on Click:{e}")
                time.sleep(.2)


    # def Click_Title_Company(self):
    #     try:
    #         if not self.company_name:
    #             raise Exception("Company name is not set. Please call Enter_Company() first.")
    #
    #         company_xpath = f"//a[@title='{self.company_name}']"
    #
    #         title = WebDriverWait(self.driver, 40).until(
    #             EC.presence_of_element_located((By.XPATH, company_xpath))
    #         )
    #
    #         self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", title)
    #         time.sleep(0.2)
    #
    #         WebDriverWait(self.driver, 20).until(
    #             EC.element_to_be_clickable((By.XPATH, company_xpath))
    #         )
    #
    #         try:
    #             title.click()
    #         except Exception:
    #             self.driver.execute_script("arguments[0].click();", title)
    #
    #         time.sleep(0.2)
    #         print(f"Click on company title successfully: {self.company_name}")
    #
    #     except Exception as e:
    #         print(f"Error on Click: {e}")
    #         time.sleep(0.2)
    #         raise

    def wait_for_loader_or_overlay_to_disappear(self, timeout=20):
        wait = WebDriverWait(self.driver, timeout)

        possible_blockers = [
            (By.XPATH, "//div[contains(@class,'ms-Overlay')]"),
            (By.XPATH, "//div[contains(@class,'loading')]"),
            (By.XPATH, "//div[contains(@class,'spinner')]"),
            (By.XPATH, "//div[contains(@class,'ms-Spinner')]"),
            (By.XPATH, "//*[contains(@class,'overlay')]"),
        ]

        for blocker in possible_blockers:
            try:
                wait.until(EC.invisibility_of_element_located(blocker))
            except TimeoutException:
                pass

    def Click_Title_Company(self):
        try:
            if not self.company_name:
                raise Exception("Company name is not set. Please call Enter_Company() first.")

            wait = WebDriverWait(self.driver, 40)

            company_name = self.company_name.strip()

            company_locators = [
                # exact title
                (By.XPATH, f"//a[normalize-space(@title)={repr(company_name)}]"),

                # title contains company name
                (By.XPATH, f"//a[contains(normalize-space(@title), {repr(company_name)})]"),

                # visible text exact
                (By.XPATH, f"//a[normalize-space()={repr(company_name)}]"),

                # visible text contains
                (By.XPATH, f"//a[contains(normalize-space(), {repr(company_name)})]"),

                # any clickable element with title
                (By.XPATH, f"//*[@title and contains(normalize-space(@title), {repr(company_name)})]"),

                # any visible text element
                (By.XPATH, f"//*[contains(normalize-space(), {repr(company_name)})]"),
            ]

            for attempt in range(5):
                print(f"Click_Title_Company attempt: {attempt + 1}")

                self.wait_for_loader_or_overlay_to_disappear()

                for locator in company_locators:
                    try:
                        elements = self.driver.find_elements(*locator)
                        print(f"Locator {locator[1]} found: {len(elements)}")

                        for element in elements:
                            try:
                                if element.is_displayed():
                                    self.driver.execute_script(
                                        "arguments[0].scrollIntoView({block:'center', inline:'center'});",
                                        element
                                    )

                                    time.sleep(0.5)

                                    self.wait_for_loader_or_overlay_to_disappear()

                                    try:
                                        element.click()
                                    except Exception:
                                        self.driver.execute_script("arguments[0].click();", element)

                                    print(f"Click on company title successfully: {company_name}")
                                    return

                            except StaleElementReferenceException:
                                continue

                    except Exception:
                        continue

                time.sleep(1)

            self.driver.save_screenshot("company_title_not_found.png")
            print("Current URL:", self.driver.current_url)
            print("Page Title:", self.driver.title)

            raise TimeoutException(f"Company title not found/clickable: {company_name}")

        except Exception as e:
            print(f"Error on Click_Title_Company: {type(e).__name__} - {e}")
            self.driver.save_screenshot("click_title_company_error.png")
            raise

    # def Click_Title_Company(self):
    #     try:
    #         if not self.company_name:
    #             raise Exception("Company name is not set. Please call Enter_Company() first.")
    #
    #         wait = WebDriverWait(self.driver, 40)
    #
    #         company_xpath = f"//a[@title={repr(self.company_name)}]"
    #
    #         for attempt in range(5):
    #             try:
    #                 print(f"Click_Title_Company attempt: {attempt + 1}")
    #
    #                 # wait until page overlay/loading disappears
    #                 self.wait_for_loader_or_overlay_to_disappear()
    #
    #                 # always re-find fresh element
    #                 title = wait.until(
    #                     EC.element_to_be_clickable((By.XPATH, company_xpath))
    #                 )
    #
    #                 self.driver.execute_script(
    #                     "arguments[0].scrollIntoView({block:'center', inline:'center'});",
    #                     title
    #                 )
    #
    #                 time.sleep(0.5)
    #
    #                 # re-find again after scroll because DOM can refresh
    #                 title = wait.until(
    #                     EC.element_to_be_clickable((By.XPATH, company_xpath))
    #                 )
    #
    #                 try:
    #                     title.click()
    #                 except ElementClickInterceptedException:
    #                     print("Normal click intercepted, using JS click with fresh element")
    #                     title = self.driver.find_element(By.XPATH, company_xpath)
    #                     self.driver.execute_script("arguments[0].click();", title)
    #
    #                 print(f"Click on company title successfully: {self.company_name}")
    #                 return
    #
    #             except StaleElementReferenceException:
    #                 print(f"Stale element found, retrying... {attempt + 1}/5")
    #                 time.sleep(1)
    #
    #         raise Exception(f"Unable to click company title after retries: {self.company_name}")
    #
    #     except Exception as e:
    #         print(f"Error on Click_Title_Company: {type(e).__name__} - {e}")
    #         self.driver.save_screenshot("click_title_company_error.png")
    #         raise


    def Click_Document(self):
        try:
            doc = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.click_document))
            time.sleep(.2)
            doc.click()
            time.sleep(.2)

            print("Click  on document section successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)



    def Click_Vat_Return_Folder(self):
        try:
            vat_folder = WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.click_vat_return_folder))
            time.sleep(.2)
            vat_folder.click()
            time.sleep(.2)

            print("Click  on vat return folder section successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)



    def Click_Year_Folder(self):
        try:
            folder = WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.click_year_folder))
            time.sleep(.2)
            folder.click()
            time.sleep(.2)

            print("Click  on Year folder section successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)



    def Click_Period_Folder(self):
        try:
            period = WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.click_period_folder))
            time.sleep(.2)
            period.click()
            time.sleep(.2)

            print("Click  on period folder section successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)



    def Click_first_file(self):
        try:
            first_file = WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.click_first_file))
            time.sleep(.2)
            first_file.click()
            time.sleep(.2)

            print("Click  on first and open file preview successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)



    def Click_Download_File(self):
        try:
            download_file = WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.click_download_file))
            time.sleep(.2)
            download_file.click()
            time.sleep(.2)

            print("File downloaded successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)



    def Click_Send_submit_mail(self):

        try:
            sumit_send_mail = WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(self.send_submit_mail))
            time.sleep(.2)
            sumit_send_mail.click()
            time.sleep(.2)

            print("Click send sumit mail successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Send_Anyway_Button(self):
        try:
            send_anyway = WebDriverWait(self.driver,20).until(EC.element_to_be_clickable(self.send_anyway_button))
            time.sleep(.2)
            send_anyway.click()
            time.sleep(.2)
            print("Click on send anyway button successfully....!!")
        except Exception as e:
            # print(f"Error on Click:{e}")
            print("This button is not showing......!")
            time.sleep(.2)





#---------------------------------------------------------------------------------------------------------------------------------------------------------


        self.click_client_section = (By.XPATH, "//a[@id='clients' and @href='/admin/clients']")
        self.click_plus_add = (By.XPATH, "//button[.//span[normalize-space()='Add']]")



    def Click_Client_Section(self):
        try:
            client = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.click_client_section))
            time.sleep(.2)
            client.click()
            time.sleep(.2)

            print("Click on Client_section successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Click_Plus_Add(self):
        try:
            plus = WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable(self.click_plus_add))
            time.sleep(.2)
            plus.click()
            time.sleep(.2)


            print("Click on Plus icon for Add button successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


























































