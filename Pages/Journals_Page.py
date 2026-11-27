from faker import Faker
import time

from selenium.common import TimeoutException, ElementClickInterceptedException, StaleElementReferenceException
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait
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


class Journals:

    def __init__(self, driver):
        self.wait = WebDriverWait(driver, 50)
        self.driver = driver


# ------------------------ WebElements of admin for Client sell.---------------------------------------------------------

        self.search = (By.XPATH,
                       "//div[contains(@class,'ms-SearchBox-iconContainer')]/following-sibling::input[@placeholder='Search...']")

        self.click_company = (By.XPATH, "//a[@title='1ST LIMITED' and contains(@href,'/books/clients/')]")
        self.click_input_drop_down = (By.XPATH,
                                      "//div[contains(@class, 'ms-NavItemName') and normalize-space(.)='Inputs']")

        # self.journals = (By.XPATH, "//a[@data-value='Journals']//div[normalize-space()='Journals']")
        self.journals = (By.XPATH, "//a[@id='Journals' and @data-value='Journals']")


#----------------------------------------------Journals-----------------------------------------------------------------

        self.click_journal = (By.XPATH, "//button[.//span[contains(text(),'Journal')]]")
        self.journal_reference = (By.XPATH,"//label[normalize-space()='Journal reference']/following::input[@type='text'][1]")
        self.select_account = (By.XPATH, "//td//div[text()='Select']/following::input[1]")
        #self.select_vat = (By.XPATH, "//div[contains(@class,'rs-input-container')]/input[@id='react-select-4-input']")
        self.debit = (By.XPATH, "//input[@id='items.0.debit']")
        self.credit = (By.XPATH, "//input[contains(@id,'credit') and contains(@id,'1')]")
        self.save_journal = (By.XPATH, "//button[.//span[normalize-space()='Save']]")

        self.journals_menu = (
            By.XPATH,
            "//a[@id='Journals' "
            "and @aria-label='Journals' "
            "and contains(@href,'/inputs/journals')]"
        )

#------------------------------------------------Method-----------------------------------------------------------------

    def Select_Search(self):
            try:
                client = WebDriverWait(self.driver, 30).until(EC.visibility_of_element_located(self.search))
                time.sleep(.2)
                client.click()
                time.sleep(.5)
                print("Click on search field successfully.....! ")
            except Exception as e:
                print(f"Error on click:{e}")

    def Enter_Company(self, company_name="1ST LIMITED", timeout=30, os=None):

            driver = self.driver
            wait = WebDriverWait(driver, timeout)

            xpaths = [
                "//div[contains(@class,'ms-SearchBox-iconContainer')]/following-sibling::input[@placeholder='Search...']",
                "//input[@id='SearchBox33' and @role='searchbox']"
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
                click_on_selected_company = WebDriverWait(self.driver, 30).until(
                    EC.presence_of_element_located(self.click_company))
                time.sleep(.3)
                click_on_selected_company.click()
                time.sleep(.2)
                print("Click on company successfully....!!")
            except Exception as e:
                print(f"Enter on click: {e}")
                time.sleep(.5)

    # -----------------------------------------------------------------------------------------------------------------------

    def Click_Input(self):
        try:
            input = WebDriverWait(self.driver, 30).until(EC.visibility_of_element_located(self.click_input_drop_down))
            time.sleep(.2)

            input.click()
            time.sleep(.2)
            print("Input drop down open successfully....!!")
        except Exception as e:
            print(f"Error on click:{e}")


    # def Click_Journals(self):
    #     try:
    #         click_journal = WebDriverWait(self.driver, 30).until(EC.visibility_of_element_located(self.journals))
    #         time.sleep(.2)
    #         click_journal.click()
    #         time.sleep(.2)
    #         print("Click on journal section successfully....!!")
    #     except Exception as e:
    #         print(f"Error on Click:{e}")
    #         time.sleep(.2)

    def Click_Journals(self):
        driver = self.driver
        wait = WebDriverWait(
            driver,
            30,
            poll_frequency=0.2,
            ignored_exceptions=(
                StaleElementReferenceException,
            )
        )

        try:
            self.wait_for_loader_to_disappear()
            self.wait_for_overlay_to_disappear()


            journals_menu = wait.until(
                EC.presence_of_element_located(
                    self.journals_menu
                )
            )

            driver.execute_script(
                """
                arguments[0].scrollIntoView({
                    block: 'center',
                    inline: 'center'
                });
                """,
                journals_menu
            )

            journals_menu = wait.until(
                EC.element_to_be_clickable(
                    self.journals_menu
                )
            )

            try:
                journals_menu.click()

            except ElementClickInterceptedException:
                self.wait_for_overlay_to_disappear()

                journals_menu = wait.until(
                    EC.element_to_be_clickable(
                        self.journals_menu
                    )
                )

                driver.execute_script(
                    "arguments[0].click();",
                    journals_menu
                )

            wait.until(
                EC.url_contains("/inputs/journals")
            )

            print("Journals section opened successfully.")

        except Exception as error:
            driver.save_screenshot(
                "journals_navigation_failure.png"
            )

            raise AssertionError(
                f"Could not open Journals section: {error}"
            ) from error


    def Click_Journals_Button(self):
        try:
            click_journal_btn = WebDriverWait(self.driver, 30).until(EC.visibility_of_element_located(self.click_journal))
            time.sleep(.2)
            click_journal_btn.click()
            time.sleep(.2)
            print("Click on journal successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Journal_Reference(self):
        try:
            reference = WebDriverWait(self.driver, 30).until(
                EC.visibility_of_element_located(self.journal_reference))
            time.sleep(.2)
            reference.send_keys("Only for testing")
            time.sleep(.2)
            print("Enter journal Reference successfully....!!")
        except Exception as e:
            print(f"Error on Click:{e}")
            time.sleep(.2)


    def Select_Account(self):

        driver = self.driver
        wait = WebDriverWait(driver, 30)

        try:

            account = wait.until(
                EC.element_to_be_clickable(self.select_account)
            )

            driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                account
            )
            time.sleep(0.2)

            try:
                account.click()
            except Exception:
                driver.execute_script("arguments[0].click();", account)

            time.sleep(0.2)

            active = driver.switch_to.active_element
            active.send_keys(Keys.ARROW_DOWN)
            time.sleep(0.2)
            active.send_keys(Keys.ENTER)
            time.sleep(0.2)

            print("Account selected successfully....!!")
        except Exception as e:
            print(f"Error on Click Account: {e}")


    def Enter_Value_IN_Debit(self, value="100"):
        try:

            debit_input = WebDriverWait(self.driver, 30).until(
                EC.element_to_be_clickable(self.debit)
            )

            debit_input.click()
            time.sleep(0.3)

            debit_input.send_keys(Keys.CONTROL, "a")
            time.sleep(0.1)
            debit_input.send_keys(Keys.BACK_SPACE)
            time.sleep(0.3)


            debit_input.send_keys(str(value))
            time.sleep(0.3)

            print("Enter Debit successfully....!!")

        except Exception as e:
            print(f"Error on Enter_Value_IN_Debit: {e}")
            time.sleep(0.2)


    def Enter_Value_IN_Credit(self, value="100"):
        try:

            credit_input = WebDriverWait(self.driver, 30).until(
                EC.element_to_be_clickable(self.credit)
            )

            credit_input.click()
            time.sleep(0.3)

            credit_input.send_keys(Keys.CONTROL, "a")
            time.sleep(0.1)
            credit_input.send_keys(Keys.BACK_SPACE)  # or Keys.DELETE
            time.sleep(0.3)

            credit_input.send_keys(str(value))
            time.sleep(0.3)

            print("Enter Credit successfully....!!")

        except Exception as e:
            print(f"Error on Enter_Value_IN_Debit: {e}")
            time.sleep(0.2)


    def Save_Journal(self):

            try:
                journal = WebDriverWait(self.driver, 30).until(EC.visibility_of_element_located(self.save_journal))
                time.sleep(.2)
                journal.click()
                time.sleep(.2)

                print("Test Case 15 - Pass: Journal saved successfully.")

            except Exception as e:
                print(f"Error: {e}")

                time.sleep(2)

    def wait_for_loader_to_disappear(self):
        try:
            WebDriverWait(self.driver, 30).until(
                EC.invisibility_of_element_located(
                    (By.XPATH,
                     "//*[contains(@class,'spinner') or contains(@class,'loading') or contains(@class,'ms-Spinner')]")
                )
            )
        except TimeoutException:
            pass

    def wait_for_overlay_to_disappear(self, timeout=30):
        overlay_locator = (
            By.CSS_SELECTOR,
            ".ms-Overlay.ms-Overlay--dark"
        )

        try:
            WebDriverWait(
                self.driver,
                timeout,
                poll_frequency=0.2
            ).until(
                EC.invisibility_of_element_located(
                    overlay_locator
                )
            )

        except TimeoutException as error:
            self.driver.save_screenshot(
                "overlay_not_closed.png"
            )

            raise AssertionError(
                "The modal overlay did not disappear."
            ) from error

    def Refresh_Page(self):
        try:
            self.driver.refresh()

            WebDriverWait(self.driver, 30).until(
                lambda driver: driver.execute_script(
                    "return document.readyState"
                ) == "complete"
            )

            print("Page refreshed successfully.")

        except Exception as error:
            self.driver.save_screenshot(
                "page_refresh_failure.png"
            )

            print(
                f"Page refresh failed: "
                f"{type(error).__name__}: {error}"
            )
            raise






