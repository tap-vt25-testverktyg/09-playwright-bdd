import re

from playwright.sync_api import expect
from behave import given, when, then
# importera Page Objekt om du använder det


@given(u'spelaren är på startsidan')
def step_given_start_page(context):
    context.page.goto(context.base_url, timeout=5000)

@when(u'spelaren klickar på knappen "Lägg till spelare"')
def step_click_add_player__show_form(context):
    show_form_button = context.page.get_by_role('button').get_by_text('Lägg till spelare')
    show_form_button.click()

@when(u'spelaren skriver in "{name}" i textfältet')
def step_fill_player_name(context, name):
    textbox = context.page.get_by_role('textbox')
    textbox.fill(name)

@then(u'spelaren "{name}" visas i aktiva rutan')
def step_first_player_shown_as_active(context, name):
    container = context.page.locator('.large')
    name_heading = container.get_by_role('heading').get_by_text(name)
    time_text = container.get_by_text('0:00.0')
    expect(name_heading).to_be_visible()
    expect(time_text).to_be_visible()

@then(u'"{name}" dyker upp på sidan med texten "0:00.0"')
def step_name_is_shown(context, name):
    label = context.page.locator('.player').get_by_text(re.compile(name + ".*0:00\.0"))
    expect(label).to_be_visible()
