import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage


@pytest.mark.ui
def test_contact_without_subject_shows_error(page):
    contact = ContactPage(page).open()
    contact.first_name.fill("Jane")
    contact.last_name.fill("Doe")
    contact.email.fill("jane.doe@example.com")
    contact.message.fill("I would like to ask a question.")
    contact.submit()

    expect(contact.subject_error).to_have_text("Subject is required")
