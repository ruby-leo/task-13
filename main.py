from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

#locators
SUCCESS_MSG_LOCATOR = (By.XPATH, "//div[@id='droppable']/p[text()='Dropped!']")
DRAG_ElEMENT_LOCATOR = (By.ID, "draggable")
DROP_ELEMENT_LOCATOR = (By.ID, "droppable")
IFRAME_LOCATOR = (By.CLASS_NAME, "demo-frame")

# --- Utility Methods ---

#Resets the page and enters the demo iframe
def prepare_demo_frame(driver):
    driver.refresh()
    iframe = driver.find_element(*IFRAME_LOCATOR)
    driver.switch_to.frame(iframe)
    return driver.find_element(*DRAG_ElEMENT_LOCATOR), driver.find_element(*DROP_ELEMENT_LOCATOR)

#Handles the setup and execution of an offset drag
def drag_to_offset(driver, xoffset, yoffset):
    drag_element, _ = prepare_demo_frame(driver)
    ActionChains(driver).drag_and_drop_by_offset(drag_element, xoffset, yoffset).perform()

#Checks if the dropped message is visible
def is_success_displayed(driver):
    elements = driver.find_elements(*SUCCESS_MSG_LOCATOR)
    return len(elements) > 0 and elements[0].is_displayed()

# --- Positive Scenarios ---

def test_drag_and_drop_to_the_center(driver):
    drag_element, drop_element = prepare_demo_frame(driver)
    ActionChains(driver).drag_and_drop(drag_element, drop_element).perform()
    assert is_success_displayed(driver), "Expected 'Dropped!' message was not found."

def test_drag_and_drop_by_offset_boundries(driver):
    #Boundary Case: Exactly half
    drag_to_offset(driver, 80, 108)
    assert is_success_displayed(driver), "Failed to drop at offset (80, 108)."

    #Boundary Case: Slightly more than half
    drag_to_offset(driver, 81, 107)
    assert is_success_displayed(driver), "Failed to drop at offset (81, 107)."

# --- Negative Scenarios ---

def test_drag_and_drop_negative_offsets(driver):
    #Case: More than half height is inside, but width is outside
    drag_to_offset(driver, 70, 75)
    assert not is_success_displayed(driver), "It is dropped when it is not supposed to"

    #Case: More than half width is inside, but height is outside
    drag_to_offset(driver, 90, 130)
    assert not is_success_displayed(driver), "It is dropped when it is not supposed to"