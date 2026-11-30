import logging
import sys
import time

import selenium.common.exceptions as sel_exc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

logger = logging.getLogger(__name__)


def fetch_webserver_info(s, b):
    b.get(s + "/info")
    php_version = b.find_element(By.XPATH, "/html/body/div/table[1]/tbody/tr/td/h1")
    logger.info(f"{php_version.text=}")
    print(f"{php_version.text=}")
    php_system_info = b.find_element(
        By.XPATH, "/html/body/div/table[2]/tbody/tr[1]/td[2]"
    )
    logger.info(f"{php_system_info.text=}")
    print(f"{php_system_info.text=}")
    php_build_date = b.find_element(
        By.XPATH, "/html/body/div/table[2]/tbody/tr[2]/td[2]"
    )
    logger.info(f"{php_build_date.text=}")
    print(f"{php_build_date.text=}")
    php_build_system = b.find_element(
        By.XPATH, "/html/body/div/table[2]/tbody/tr[3]/td[2]"
    )
    logger.info(f"{php_build_system.text=}")
    print(f"{php_build_system.text=}")

    # SERVERS HAVE Differing order
    # php_build_provider = b.find_element(By.XPATH, '/html/body/div/table[2]/tbody/tr[1]/td[4]')
    # php_server_api = b.find_element(By.XPATH, '/html/body/div/table[2]/tbody/tr[1]/td[5]')
    # # php_version = server_php_info


def check(
    driver,
    nav_menu_links: dict,
    site: str,
) -> object:
    """
    Function browses through the site navigation bar links

    :param driver:
    :param nav_menu_links: html links found in navigation bar
    :param site: url
    :return: driver
    """
    fetch_webserver_info(site, driver)

    logger.info(f"Browsing menu bar... {', '.join(list(nav_menu_links.values()))}")
    try:
        driver.get(site)
        WebDriverWait(driver, 500)
    except sel_exc.WebDriverException as err:
        if "ERR_CONNECTION_REFUSED" in str(err.msg):  # CHROME
            logger.error(f"{err.msg}")
            driver.close()
            sys.exit()

        if "Reached error page" in str(err.msg):  # Firefox
            logger.error(f"{err.msg}")
            driver.close()
            sys.exit()

    for href in nav_menu_links.values():
        try:
            driver.get(f"{site}/{href}")
            time.sleep(1)

        except sel_exc.WebDriverException:
            logger.exception("driver issue")

    return driver
